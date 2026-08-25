#!/usr/bin/env python3
"""Classify imported legacy skills and prepare legal verification queues."""

from __future__ import annotations

import datetime as dt
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path


P0_SKILLS = {
    "phan-cap-tham-quyen-xa",
    "dat-dai-xa",
    "cap-giay-chung-nhan-qsd-dat",
    "cap-phep-xay-dung-xa",
    "tiep-cong-dan-khieu-nai-to-cao",
    "tai-chinh-ngan-sach-xa",
    "dau-tu-cong-xa",
    "tham-dinh-van-ban-ubnd-xa",
    "quan-ly-can-bo-cong-chuc-xa",
    "quan-ly-khoang-san-nghia-lam",
    "tu-phap-ho-tich-xa",
    "an-ninh-trat-tu-xa",
    "quy-hoach-xay-dung-xa",
    "tham-dinh-du-an-xay-dung-xa",
    "lua-chon-nha-thau-hop-dong-xa",
    "danh-gia-cong-chuc-xa",
    "sap-xep-nhan-su-giao-duc-xa",
    "bo-may-phong-chuyen-mon-xa",
}

BATCH_01 = [
    "phan-cap-tham-quyen-xa",
    "dat-dai-xa",
    "cap-giay-chung-nhan-qsd-dat",
    "cap-phep-xay-dung-xa",
    "tiep-cong-dan-khieu-nai-to-cao",
    "tai-chinh-ngan-sach-xa",
    "dau-tu-cong-xa",
    "tham-dinh-van-ban-ubnd-xa",
    "quan-ly-can-bo-cong-chuc-xa",
    "quan-ly-khoang-san-nghia-lam",
]

LOCALIZATION_PATTERNS = {
    "locality-name": [r"Nghĩa Lâm", r"NGHĨA LÂM", r"Nghia Lam", r"nghia-lam"],
    "personnel-name": [r"Phan Văn Hiển", r"Nguyễn Hùng Cường", r"Nguyễn Huy Anh"],
    "village/hamlet": [r"\bxóm\b", r"\bthôn\b", r"26 thôn"],
    "local-document": [r"QĐ\s*\d+/(?:QĐ-)?UBND", r"Quy chế.*Nghĩa Lâm", r"Đảng ủy xã Nghĩa Lâm"],
    "local-procedure": [r"tại Nghĩa Lâm", r"áp dụng tại Nghĩa Lâm", r"thực tế tại Nghĩa Lâm"],
    "local-path": [r"[A-Z]:\\", r"/Users/", r"/home/"],
}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def text_for(skill_dir: Path) -> str:
    chunks = []
    for path in skill_dir.rglob("*.md"):
        chunks.append(path.read_text(encoding="utf-8", errors="ignore"))
    return "\n".join(chunks)


def relocate_legacy_manager(repo: Path) -> None:
    source = repo / "skills" / "unclassified" / "quan-tri-bo-skill-xa"
    target = repo / "reports" / "repository-audit" / "legacy-source" / "quan-tri-bo-skill-xa"
    if not source.exists():
        return
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(target))


def priority_for(skill_id: str, reference_count: int) -> str:
    if skill_id in P0_SKILLS:
        return "P0"
    if reference_count:
        return "P1"
    return "P3"


def localization_counts(skill_dir: Path) -> dict[str, int]:
    text = text_for(skill_dir)
    counts = {}
    for category, patterns in LOCALIZATION_PATTERNS.items():
        count = 0
        for pattern in patterns:
            count += len(re.findall(pattern, text, re.IGNORECASE))
        if count:
            counts[category] = count
    other = 0
    if "Nghệ An" in text:
        other += text.count("Nghệ An")
    if other:
        counts["other"] = other
    return counts


def registry_by_skill(repo: Path) -> list[dict]:
    return load(repo / "skill-registry.yaml").get("skills", [])


def references_by_skill(repo: Path) -> dict[str, list[dict]]:
    refs = {}
    for skill in registry_by_skill(repo):
        path = repo / skill["path"]
        refs[skill["id"]] = load(path / "references.yaml").get("references", [])
    return refs


def update_skill_registry(repo: Path) -> tuple[list[dict], Counter]:
    registry_path = repo / "skill-registry.yaml"
    registry = load(registry_path)
    skills = registry.get("skills", [])
    priority_counts = Counter()
    for skill in skills:
        refs = skill.get("reference_count", 0)
        if skill["id"] == "quan-tri-bo-skill-xa" and skill["group"] == "common":
            skill.update(
                {
                    "migration_priority": "canonical",
                    "localization_required": False,
                    "legal_verification_required": False,
                    "runtime_status": "canonical_runtime",
                }
            )
            continue
        priority = priority_for(skill["id"], refs)
        priority_counts[priority] += 1
        skill_dir = repo / skill["path"]
        loc = localization_counts(skill_dir)
        skill.update(
            {
                "migration_priority": priority,
                "localization_required": bool(loc),
                "legal_verification_required": bool(refs),
                "runtime_status": "legacy_runtime_needs_migration",
            }
        )
    write(registry_path, registry)
    return skills, priority_counts


def write_backlog(repo: Path, skills: list[dict]) -> Counter:
    rows = []
    counts = Counter()
    for skill in skills:
        if skill["id"] == "quan-tri-bo-skill-xa" and skill["group"] == "common":
            continue
        priority = skill.get("migration_priority", priority_for(skill["id"], skill.get("reference_count", 0)))
        counts[priority] += 1
        labels = []
        if skill.get("legal_verification_required"):
            labels.append("legal-verification")
        if skill.get("localization_required"):
            labels.append("localization")
        labels.append("structure")
        risk = {
            "P0": "Critical legal/authority workflow risk",
            "P1": "Legal references require verification",
            "P2": "Portability/localization risk",
            "P3": "Structural/documentation cleanup",
        }[priority]
        if priority == "P0":
            work = "Prioritize legal authority verification, then migrate metadata/tests and localization."
            milestone = "v0.8.x legal triage"
        elif priority == "P1":
            work = "Verify extracted legal references before relying on the skill operationally."
            milestone = "v0.9.0 migration"
        elif priority == "P2":
            work = "Parameterize locality-specific content or move it into a local extension/profile."
            milestone = "v0.9.0 portability"
        else:
            work = "Complete structure, docs, naming, and test cleanup."
            milestone = "v0.9.0 cleanup"
        rows.append((priority, skill["id"], ",".join(labels), risk, work, milestone))
    order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    rows.sort(key=lambda row: (order[row[0]], row[1]))
    lines = [
        "# Skill Migration Backlog",
        "",
        f"Date: {dt.date.today().isoformat()}",
        "",
        "## Totals",
        "",
        f"- P0: {counts['P0']}",
        f"- P1: {counts['P1']}",
        f"- P2: {counts['P2']}",
        f"- P3: {counts['P3']}",
        "",
        "| Priority | Skill ID | Labels | Status | Risk | Required work | Proposed milestone |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(f"| {row[0]} | {row[1]} | {row[2]} | legacy_needs_migration | {row[3]} | {row[4]} | {row[5]} |")
    (repo / "reports" / "repository-audit" / "skill-migration-backlog.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


def write_legal_triage(repo: Path, skills: list[dict]) -> None:
    by_id = {skill["id"]: skill for skill in skills}
    refs = references_by_skill(repo)
    lines = [
        "# Legal Triage Batch 01",
        "",
        f"Date: {dt.date.today().isoformat()}",
        "",
        "| Skill ID | Legal references | Unique documents | Risk type | Priority reason | Current status | Verification needed | Dependencies |",
        "|---|---:|---:|---|---|---|---|---|",
    ]
    for skill_id in BATCH_01:
        if skill_id not in by_id:
            continue
        skill_refs = refs.get(skill_id, [])
        occurrences = sum(item.get("occurrences", 1) for item in skill_refs)
        dependencies = ", ".join(by_id[skill_id].get("dependencies", [])) or "None"
        if "dat" in skill_id or "giay-chung-nhan" in skill_id:
            risk_type = "land/authority"
        elif "cap-phep" in skill_id or "xay-dung" in skill_id:
            risk_type = "permit/construction"
        elif "tai-chinh" in skill_id or "dau-tu" in skill_id:
            risk_type = "finance/investment"
        elif "khieu-nai" in skill_id:
            risk_type = "complaint/administrative remedy"
        elif "can-bo" in skill_id:
            risk_type = "personnel/competence"
        else:
            risk_type = "authority/legal review"
        lines.append(
            f"| {skill_id} | {occurrences} | {len(skill_refs)} | {risk_type} | High consequence if authority or legal basis is wrong | "
            "pending_verification | Confirm current legal status, authority chain, expiry/supersession, and official source evidence | "
            f"{dependencies} |"
        )
    (repo / "reports" / "legal-audit" / "legal-triage-batch-01.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_verification_queue(repo: Path, skills: list[dict]) -> None:
    refs = references_by_skill(repo)
    affected: dict[str, dict] = defaultdict(lambda: {"affected_skills": set(), "occurrence_count": 0, "raw_citation": None})
    priority_by_skill = {skill["id"]: skill.get("migration_priority") for skill in skills}
    for skill_id, items in refs.items():
        for item in items:
            rid = item.get("registry_id")
            affected[rid]["affected_skills"].add(skill_id)
            affected[rid]["occurrence_count"] += item.get("occurrences", 1)
            affected[rid]["raw_citation"] = item.get("raw_citation")
    queue = []
    for rid, data in sorted(affected.items(), key=lambda kv: (-kv[1]["occurrence_count"], kv[0])):
        priorities = {priority_by_skill.get(skill_id, "P1") for skill_id in data["affected_skills"]}
        priority = "P0" if "P0" in priorities else "P1"
        queue.append(
            {
                "registry_id": rid,
                "raw_citation": data["raw_citation"],
                "affected_skills": sorted(data["affected_skills"]),
                "occurrence_count": data["occurrence_count"],
                "risk_level": "high" if priority == "P0" else "medium",
                "verification_priority": priority,
                "current_status": "pending_verification",
                "required_evidence": [
                    "official source URL or gazette record",
                    "issued/effective date",
                    "expiry or supersession status",
                    "verified replacement chain if any",
                ],
                "replacement_candidate": None,
                "replacement_candidate_status": "unverified_candidate",
            }
        )
    write(repo / "legal" / "verification-queue.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "items": queue})


def write_localization_backlog(repo: Path, skills: list[dict]) -> Counter:
    counts = Counter()
    lines = [
        "# Localization Backlog",
        "",
        f"Date: {dt.date.today().isoformat()}",
        "",
        "| Skill ID | Hard-code types | Count | Impact | Parameterization strategy | Proposed milestone |",
        "|---|---|---:|---|---|---|",
    ]
    for skill in skills:
        if skill["group"] != "unclassified":
            continue
        loc = localization_counts(repo / skill["path"])
        if not loc:
            continue
        counts["skills"] += 1
        for key in loc:
            counts[key] += 1
        impact = "high" if {"personnel-name", "local-document", "local-procedure"} & set(loc) else "medium"
        strategy = "parameterize profile fields; keep local extension for internal procedures" if impact == "high" else "parameterize locality names"
        lines.append(f"| {skill['id']} | {', '.join(sorted(loc))} | {sum(loc.values())} | {impact} | {strategy} | v0.9.0 portability |")
    (repo / "reports" / "repository-audit" / "localization-backlog.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


def update_initial_audit(repo: Path, counts: Counter, loc_counts: Counter, skills: list[dict]) -> None:
    path = repo / "reports" / "repository-audit" / "initial-audit.md"
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"- Total skills: \d+", f"- Total runtime skills: {len(skills)}", text)
    text = re.sub(r"- Legacy / needs-migration skills: \d+", f"- Legacy / needs-migration skills: {len([s for s in skills if s.get('runtime_status') == 'legacy_runtime_needs_migration'])}", text)
    text = re.sub(r"- Duplicate skill IDs: \d+", "- Duplicate skill IDs: 0", text)
    text = re.sub(r"- Unclassified skills: \d+", f"- Unclassified runtime skills: {len([s for s in skills if s['group'] == 'unclassified'])}", text)
    text = re.sub(r"- Skills with Nghia Lam hard-code: \d+", f"- Skills with Nghia Lam hard-code: {loc_counts['skills']}", text)
    text = text.replace(
        "One duplicate skill ID was found:\n\n- `quan-tri-bo-skill-xa` exists as the v0.8 foundation management skill under `skills/common/quan-tri-bo-skill-xa` and as the source library legacy skill under `skills/unclassified/quan-tri-bo-skill-xa`.\n\nNo exact duplicate content groups were confirmed in this pass.",
        "Duplicate runtime skill IDs have been resolved. The foundation `skills/common/quan-tri-bo-skill-xa` is canonical. The source-library legacy `quan-tri-bo-skill-xa` was preserved as historical migration material under `reports/repository-audit/legacy-source/quan-tri-bo-skill-xa` and is no longer counted in the runtime skill registry.",
    )
    text = text.replace(
        "No skills were merged in this pass. The duplicate `quan-tri-bo-skill-xa` requires a later review to decide canonical content, migration strategy, and whether the legacy source should remain as historical source material or be folded into the foundation skill.",
        "No skills were merged in this pass. The legacy `quan-tri-bo-skill-xa` remains available as source material for later selective migration into the canonical foundation management skill.",
    )
    marker = "\n## Source Import\n"
    addition = (
        "\n## Migration Classification\n\n"
        f"- P0: {counts['P0']}\n"
        f"- P1: {counts['P1']}\n"
        f"- P2: {counts['P2']}\n"
        f"- P3: {counts['P3']}\n"
        "- Batch 1 legal triage file: `reports/legal-audit/legal-triage-batch-01.md`\n"
        "- Legal verification queue: `legal/verification-queue.yaml`\n"
        "- Localization backlog: `reports/repository-audit/localization-backlog.md`\n"
    )
    if "## Migration Classification" not in text:
        text = text.replace(marker, addition + marker)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    repo = Path(".").resolve()
    relocate_legacy_manager(repo)
    import commune_skills

    commune_skills.write_skill_registry(repo)
    skills, _ = update_skill_registry(repo)
    counts = write_backlog(repo, skills)
    write_legal_triage(repo, skills)
    write_verification_queue(repo, skills)
    loc_counts = write_localization_backlog(repo, skills)
    update_initial_audit(repo, counts, loc_counts, skills)
    print(json.dumps({"skills": len(skills), "backlog": dict(counts), "localized_skills": loc_counts["skills"]}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
