#!/usr/bin/env python3
"""Import the existing local skill library without rewriting business content."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path


ALLOWED_EXTENSIONS = {".md", ".txt"}
EXCLUDED_DIR_NAMES = {
    "__pycache__",
    ".git",
    ".venv",
    "venv",
    ".pytest_cache",
    "backup",
    "outputs",
    "build",
    "dist",
}
LOCALITY_PATTERNS = [
    "Nghĩa Lâm",
    "Nghia Lam",
    "NGHĨA LÂM",
    "nghia-lam",
    "nghia_lam",
]
SECRET_PATTERNS = [
    re.compile(r"api[_-]?key", re.IGNORECASE),
    re.compile(r"token", re.IGNORECASE),
    re.compile(r"secret", re.IGNORECASE),
    re.compile(r"\.env", re.IGNORECASE),
]
LEGAL_PATTERNS = [
    re.compile(r"\bLuật\s+[A-ZĐÂĂÊÔƠƯ][^|\n;,.]{0,90}(?:\d{4})?", re.IGNORECASE),
    re.compile(r"\bNĐ\s*\d+(?:/\d{4})?(?:/[A-ZĐ-]+)?", re.IGNORECASE),
    re.compile(r"\bNghị định(?:\s+số)?\s*\d+(?:/\d{4})?(?:/[A-ZĐ-]+)?", re.IGNORECASE),
    re.compile(r"\bTT\s*\d+/\d{4}/TT-[A-ZĐ]+", re.IGNORECASE),
    re.compile(r"\bThông tư(?:\s+số)?\s*\d+/\d{4}/TT-[A-ZĐ]+", re.IGNORECASE),
    re.compile(r"\bQĐ\s*\d+(?:/\d{4})?(?:/[A-ZĐ-]+)?", re.IGNORECASE),
    re.compile(r"\bQuyết định(?:\s+số)?\s*\d+(?:/[A-ZĐ-]+)?", re.IGNORECASE),
    re.compile(r"\bNQ\s*\d+(?:/\d{4})?(?:/[A-ZĐ-]+)?", re.IGNORECASE),
    re.compile(r"\bNghị quyết(?:\s+số)?\s*\d+(?:/[A-ZĐ-]+)?", re.IGNORECASE),
    re.compile(r"\bCV\s*\d+(?:/[A-ZĐ0-9&-]+)?", re.IGNORECASE),
    re.compile(r"\bCông văn(?:\s+số)?\s*\d+(?:/[A-ZĐ0-9&-]+)?", re.IGNORECASE),
]
LINK_PATTERNS = [
    re.compile(r"\[[^\]]+\]\(([^)]+\.md)\)"),
    re.compile(r"`([^`]+\.md)`"),
]


def read_json_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return {}
    return json.loads(text)


def write_json_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slug(value: str) -> str:
    value = value.lower()
    replacements = {
        "đ": "d",
        "Đ": "d",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")[:96] or "unknown"


def legal_id(raw: str) -> str:
    digest = hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]
    return f"pending-{slug(raw)}-{digest}"


def safe_files(skill_dir: Path) -> list[Path]:
    files = []
    for path in skill_dir.rglob("*"):
        if not path.is_file():
            continue
        parts = set(path.relative_to(skill_dir).parts)
        if parts & EXCLUDED_DIR_NAMES:
            continue
        if path.suffix.lower() not in ALLOWED_EXTENSIONS:
            continue
        if any(pattern.search(path.name) for pattern in SECRET_PATTERNS):
            continue
        files.append(path)
    return sorted(files)


def title_from_skill(skill_md: Path, fallback: str) -> str:
    if not skill_md.exists():
        return fallback
    for line in skill_md.read_text(encoding="utf-8", errors="ignore").splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
        if stripped.startswith("name:"):
            return stripped.split(":", 1)[1].strip().strip('"')
    return fallback


def extract_version(skill_dir: Path, skill_md: Path) -> str:
    version_file = skill_dir / "VERSION.md"
    if version_file.exists():
        match = re.search(r"\d+\.\d+\.\d+", version_file.read_text(encoding="utf-8", errors="ignore"))
        if match:
            return match.group(0)
    if skill_md.exists():
        match = re.search(r"\bversion:\s*[\"']?(\d+\.\d+\.\d+)", skill_md.read_text(encoding="utf-8", errors="ignore"), re.IGNORECASE)
        if match:
            return match.group(1)
    return "0.0.0"


def text_files(root: Path) -> list[Path]:
    return sorted(path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in ALLOWED_EXTENSIONS)


def find_legal_refs(skill_dir: Path) -> dict[str, dict]:
    refs: dict[str, dict] = {}
    for path in text_files(skill_dir):
        rel = str(path.relative_to(skill_dir)).replace("\\", "/")
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in LEGAL_PATTERNS:
            for match in pattern.finditer(text):
                raw = " ".join(match.group(0).split()).strip(" .,:;|")
                if len(raw) < 5:
                    continue
                ref_id = legal_id(raw)
                entry = refs.setdefault(ref_id, {"registry_id": ref_id, "raw_citation": raw, "occurrences": 0, "source_files": set()})
                entry["occurrences"] += 1
                entry["source_files"].add(rel)
    return refs


def find_missing_links(skill_dir: Path) -> list[str]:
    missing = set()
    for path in text_files(skill_dir):
        text = path.read_text(encoding="utf-8", errors="ignore")
        base = path.parent
        for pattern in LINK_PATTERNS:
            for match in pattern.finditer(text):
                target = match.group(1).split("#", 1)[0].strip()
                if target.startswith(("http://", "https://", "mailto:")):
                    continue
                candidate = (base / target).resolve()
                try:
                    candidate.relative_to(skill_dir.resolve())
                except ValueError:
                    continue
                if not candidate.exists():
                    missing.add(str((path.relative_to(skill_dir).parent / target)).replace("\\", "/"))
    return sorted(missing)


def has_locality(skill_dir: Path) -> bool:
    for path in text_files(skill_dir):
        text = path.read_text(encoding="utf-8", errors="ignore")
        if any(pattern in text for pattern in LOCALITY_PATTERNS):
            return True
    return False


def copy_skill(source_skill: Path, target_skill: Path) -> None:
    target_skill.mkdir(parents=True, exist_ok=True)
    for source_file in safe_files(source_skill):
        relative = source_file.relative_to(source_skill)
        target_file = target_skill / relative
        target_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_file, target_file)


def ensure_metadata(target_skill: Path, skill_id: str, source_skill: Path, refs: dict[str, dict]) -> None:
    skill_md = target_skill / "SKILL.md"
    manifest_path = target_skill / "manifest.yaml"
    if not manifest_path.exists():
        write_json_yaml(
            manifest_path,
            {
                "id": skill_id,
                "name": title_from_skill(skill_md, skill_id),
                "version": extract_version(source_skill, skill_md),
                "status": "legacy_imported",
                "scope": {"level": "commune", "domain": "unknown"},
                "risk_level": "high" if refs else "medium",
                "dependencies": [],
                "last_verified": "2026-08-25",
                "compliance_state": "legacy_needs_migration",
                "review_state": "pending_review",
                "source_path": str(source_skill),
            },
        )
    references = []
    for ref in sorted(refs.values(), key=lambda item: item["raw_citation"].lower()):
        references.append(
            {
                "registry_id": ref["registry_id"],
                "raw_citation": ref["raw_citation"],
                "occurrences": ref["occurrences"],
                "source_files": sorted(ref["source_files"]),
                "verification_status": "pending_verification",
            }
        )
    write_json_yaml(target_skill / "references.yaml", {"references": references})
    if not (target_skill / "CHANGELOG.md").exists():
        (target_skill / "CHANGELOG.md").write_text(
            "# Changelog\n\n## 0.0.0 - 2026-08-25\n\n- Imported from existing local skill library without changing business content.\n",
            encoding="utf-8",
        )
    tests_dir = target_skill / "tests"
    tests_dir.mkdir(exist_ok=True)
    for name in ("normal.yaml", "edge-cases.yaml", "authority.yaml"):
        path = tests_dir / name
        if not path.exists():
            write_json_yaml(path, {"cases": [], "status": "pending_migration"})


def update_legal_registry(repo: Path, refs_by_skill: dict[str, dict[str, dict]]) -> None:
    registry_path = repo / "legal" / "national.yaml"
    registry = read_json_yaml(registry_path)
    documents = registry.setdefault("documents", [])
    existing = {doc.get("id") for doc in documents}
    for refs in refs_by_skill.values():
        for ref in refs.values():
            if ref["registry_id"] in existing:
                continue
            documents.append(
                {
                    "id": ref["registry_id"],
                    "number": ref["raw_citation"],
                    "title": ref["raw_citation"],
                    "issued_date": None,
                    "effective_date": None,
                    "expiry_date": None,
                    "status": "pending_verification",
                    "verification": {
                        "status": "pending_verification",
                        "source": None,
                        "verified_at": None,
                    },
                    "supersedes": [],
                    "superseded_by": [],
                }
            )
            existing.add(ref["registry_id"])
    documents.sort(key=lambda doc: doc.get("title") or "")
    write_json_yaml(registry_path, registry)


def write_reports(repo: Path, source: Path, imported: list[dict], excluded: list[str], duplicate_ids: list[str]) -> None:
    report = repo / "reports" / "repository-audit" / "source-library-inventory.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    total_refs = sum(item["legal_reference_count"] for item in imported)
    hardcoded = [item for item in imported if item["hardcoded_nghia_lam"]]
    missing_links = sum(len(item["missing_links"]) for item in imported)
    lines = [
        "# Source Library Inventory",
        "",
        f"Date: {dt.date.today().isoformat()}",
        f"Source: `{source}`",
        "",
        "## Summary",
        "",
        f"- Source skill directories: {len(imported)}",
        f"- Source files imported: {sum(item['file_count'] for item in imported)}",
        f"- Skills with SKILL.md: {sum(1 for item in imported if item['has_skill_md'])}",
        f"- Skills without SKILL.md: {sum(1 for item in imported if not item['has_skill_md'])}",
        f"- Legal references extracted: {total_refs}",
        f"- Skills with Nghia Lam hard-code: {len(hardcoded)}",
        f"- Duplicate skill IDs after import: {len(duplicate_ids)}",
        f"- Missing internal markdown references: {missing_links}",
        "",
        "## Excluded Source Areas",
        "",
    ]
    lines.extend(f"- `{item}`" for item in excluded)
    lines.extend(
        [
            "",
            "## Imported Skills",
            "",
            "| Skill ID | Files | Legal refs | Hard-code Nghia Lam | Missing links | Target path |",
            "|---|---:|---:|---|---:|---|",
        ]
    )
    for item in imported:
        lines.append(
            f"| {item['id']} | {item['file_count']} | {item['legal_reference_count']} | "
            f"{'yes' if item['hardcoded_nghia_lam'] else 'no'} | {len(item['missing_links'])} | {item['target_path']} |"
        )
    lines.extend(["", "## Duplicate IDs", ""])
    lines.extend(f"- `{item}`" for item in duplicate_ids) if duplicate_ids else lines.append("None")
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_backlog(repo: Path, imported: list[dict], duplicate_ids: list[str]) -> None:
    path = repo / "reports" / "repository-audit" / "skill-migration-backlog.md"
    rows = []
    for item in imported:
        if item["legal_reference_count"]:
            priority = "P0"
            risk = "Legal references require verification"
            action = "Verify all extracted references and migrate references.yaml to reviewed registry IDs"
        elif item["id"] in duplicate_ids:
            priority = "P1"
            risk = "Duplicate skill ID"
            action = "Decide canonical skill or preserve as documented legacy version"
        elif item["hardcoded_nghia_lam"]:
            priority = "P2"
            risk = "Hard-coded locality context"
            action = "Move locality-specific values into profiles/local references after legal/content review"
        else:
            priority = "P3"
            risk = "Legacy structure"
            action = "Complete migration tests and domain classification"
        rows.append((priority, item["id"], risk, action))
    order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    rows.sort(key=lambda row: (order[row[0]], row[1]))
    counts = Counter(row[0] for row in rows)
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
        "| Priority | Skill ID | Status | Risk | Required work | Proposed milestone |",
        "|---|---|---|---|---|---|",
    ]
    for priority, skill_id, risk, action in rows:
        milestone = "v0.8.x legal triage" if priority == "P0" else "v0.9.0 migration"
        lines.append(f"| {priority} | {skill_id} | legacy_needs_migration | {risk} | {action} | {milestone} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=r"D:\1.Skill_dieu_hanh_xa")
    parser.add_argument("--repo", default=".")
    args = parser.parse_args()
    source_root = Path(args.source).resolve()
    repo = Path(args.repo).resolve()
    source_skills = source_root / "skills"
    target_root = repo / "skills" / "unclassified"
    excluded = ["backup/", "outputs/", "vanban-goc/", "chuan/ (not under source skills/)"]
    imported = []
    refs_by_skill: dict[str, dict[str, dict]] = {}

    for source_skill in sorted(path for path in source_skills.iterdir() if path.is_dir()):
        skill_id = source_skill.name
        target_skill = target_root / skill_id
        copy_skill(source_skill, target_skill)
        refs = find_legal_refs(target_skill)
        refs_by_skill[skill_id] = refs
        ensure_metadata(target_skill, skill_id, source_skill, refs)
        imported.append(
            {
                "id": skill_id,
                "source_path": str(source_skill),
                "target_path": str(target_skill.relative_to(repo)).replace("\\", "/"),
                "file_count": len(safe_files(source_skill)),
                "has_skill_md": (source_skill / "SKILL.md").exists(),
                "legal_reference_count": len(refs),
                "hardcoded_nghia_lam": has_locality(target_skill),
                "missing_links": find_missing_links(target_skill),
            }
        )

    all_ids = [item["id"] for item in imported]
    existing_common = repo / "skills" / "common" / "quan-tri-bo-skill-xa"
    if existing_common.exists():
        all_ids.append("quan-tri-bo-skill-xa")
    duplicate_ids = sorted(item for item, count in Counter(all_ids).items() if count > 1)
    update_legal_registry(repo, refs_by_skill)
    write_reports(repo, source_root, imported, excluded, duplicate_ids)
    write_backlog(repo, imported, duplicate_ids)
    print(json.dumps({"imported": len(imported), "legal_references": sum(item["legal_reference_count"] for item in imported), "duplicates": duplicate_ids}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
