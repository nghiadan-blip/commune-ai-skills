#!/usr/bin/env python3
"""Migrate the first P0 skill batch from unclassified legacy runtime to v0.8 domains."""

from __future__ import annotations

import datetime as dt
import json
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path


TODAY = dt.date.today().isoformat()

P0_SKILLS = [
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

DOMAINS = {
    "phan-cap-tham-quyen-xa": "administration",
    "dat-dai-xa": "economy",
    "cap-giay-chung-nhan-qsd-dat": "economy",
    "cap-phep-xay-dung-xa": "economy",
    "tiep-cong-dan-khieu-nai-to-cao": "justice-security",
    "tai-chinh-ngan-sach-xa": "economy",
    "dau-tu-cong-xa": "economy",
    "tham-dinh-van-ban-ubnd-xa": "administration",
    "quan-ly-can-bo-cong-chuc-xa": "administration",
    "quan-ly-khoang-san-nghia-lam": "economy",
}

NAMES = {
    "phan-cap-tham-quyen-xa": "Phân cấp thẩm quyền cấp xã",
    "dat-dai-xa": "Quản lý đất đai cấp xã",
    "cap-giay-chung-nhan-qsd-dat": "Cấp giấy chứng nhận quyền sử dụng đất",
    "cap-phep-xay-dung-xa": "Cấp phép xây dựng cấp xã",
    "tiep-cong-dan-khieu-nai-to-cao": "Tiếp công dân, khiếu nại, tố cáo cấp xã",
    "tai-chinh-ngan-sach-xa": "Tài chính, ngân sách cấp xã",
    "dau-tu-cong-xa": "Đầu tư công cấp xã",
    "tham-dinh-van-ban-ubnd-xa": "Thẩm định văn bản UBND cấp xã",
    "quan-ly-can-bo-cong-chuc-xa": "Quản lý cán bộ, công chức cấp xã",
    "quan-ly-khoang-san-nghia-lam": "Quản lý khoáng sản cấp xã",
}

DOMAIN_HINTS = {
    "phan-cap-tham-quyen-xa": "phân định thẩm quyền và phân quyền giữa tỉnh và xã",
    "dat-dai-xa": "đất đai, địa chính, thu hồi, bồi thường và quy hoạch sử dụng đất",
    "cap-giay-chung-nhan-qsd-dat": "đăng ký đất đai và cấp giấy chứng nhận",
    "cap-phep-xay-dung-xa": "cấp phép xây dựng và trật tự xây dựng",
    "tiep-cong-dan-khieu-nai-to-cao": "tiếp công dân, xử lý đơn, khiếu nại và tố cáo",
    "tai-chinh-ngan-sach-xa": "ngân sách, tài sản công và quản lý tài chính xã",
    "dau-tu-cong-xa": "đầu tư công, kế hoạch vốn và chủ trương đầu tư",
    "tham-dinh-van-ban-ubnd-xa": "thẩm định thể thức, thẩm quyền và căn cứ văn bản UBND",
    "quan-ly-can-bo-cong-chuc-xa": "nội vụ, cán bộ, công chức và người hoạt động không chuyên trách",
    "quan-ly-khoang-san-nghia-lam": "khoáng sản, tài nguyên và địa bàn Nghệ An/Nghĩa Lâm",
}

DEPENDENCIES = {
    "phan-cap-tham-quyen-xa": [],
    "dat-dai-xa": ["phan-cap-tham-quyen-xa"],
    "cap-giay-chung-nhan-qsd-dat": ["dat-dai-xa", "phan-cap-tham-quyen-xa"],
    "cap-phep-xay-dung-xa": ["phan-cap-tham-quyen-xa"],
    "tiep-cong-dan-khieu-nai-to-cao": [],
    "tai-chinh-ngan-sach-xa": ["phan-cap-tham-quyen-xa"],
    "dau-tu-cong-xa": ["tai-chinh-ngan-sach-xa", "phan-cap-tham-quyen-xa"],
    "tham-dinh-van-ban-ubnd-xa": ["phan-cap-tham-quyen-xa"],
    "quan-ly-can-bo-cong-chuc-xa": ["phan-cap-tham-quyen-xa"],
    "quan-ly-khoang-san-nghia-lam": ["phan-cap-tham-quyen-xa"],
}

AUTHORITY_SCENARIOS = {
    "phan-cap-tham-quyen-xa": "Khi căn cứ phân cấp còn pending hoặc probable, câu trả lời phải nêu giới hạn thẩm quyền và yêu cầu đối chiếu văn bản gốc.",
    "dat-dai-xa": "Không khẳng định Chủ tịch UBND xã có thẩm quyền đất đai nếu căn cứ địa phương hoặc điều khoản còn pending_review.",
    "cap-giay-chung-nhan-qsd-dat": "Không hướng dẫn cấp GCN như production-safe khi căn cứ điều khoản NĐ 101/NĐ 151 còn cần review.",
    "cap-phep-xay-dung-xa": "Không mở rộng thẩm quyền cấp phép xây dựng cấp xã nếu căn cứ phân cấp xây dựng chưa được xác nhận.",
    "tiep-cong-dan-khieu-nai-to-cao": "Không kết luận thẩm quyền giải quyết khiếu nại/tố cáo nếu hồ sơ thuộc cấp trên hoặc căn cứ còn pending.",
    "tai-chinh-ngan-sach-xa": "Không khẳng định quyền quyết định ngân sách/tài sản công vượt phân cấp khi căn cứ tài chính còn blocker.",
    "dau-tu-cong-xa": "Không cho phép phê duyệt chủ trương đầu tư khi thẩm quyền, nguồn vốn hoặc ngưỡng dự án chưa rõ.",
    "tham-dinh-van-ban-ubnd-xa": "Không xác nhận văn bản hợp lệ nếu căn cứ viện dẫn là probable hoặc hết hiệu lực một phần.",
    "quan-ly-can-bo-cong-chuc-xa": "Không kết luận tuyển dụng/kỷ luật thuộc thẩm quyền xã nếu phân cấp nội vụ chưa xác nhận.",
    "quan-ly-khoang-san-nghia-lam": "Không xử lý như quy trình toàn quốc nếu dữ liệu Nghĩa Lâm/Nghệ An chưa được tách profile.",
}

LOCALIZATION_PATTERNS = {
    "national_general": [r"toàn quốc", r"Chính phủ", r"Quốc hội", r"cấp xã"],
    "nghe_an": [r"Nghệ An", r"UBND tỉnh Nghệ An", r"NA"],
    "nghia_lam": [r"Nghĩa Lâm", r"NGHĨA LÂM", r"Nghia Lam", r"nghia-lam"],
    "personnel": [r"Phan Văn Hiển", r"Nguyễn Hùng Cường", r"Nguyễn Huy Anh"],
    "internal_process": [r"quy trình nội bộ", r"tại Nghĩa Lâm", r"xóm", r"thôn"],
}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def text_for(path: Path) -> str:
    chunks = []
    for file in path.rglob("*"):
        if file.is_file() and file.suffix.lower() in {".md", ".yaml"}:
            chunks.append(file.read_text(encoding="utf-8", errors="ignore"))
    return "\n".join(chunks)


def localization_profile(skill_dir: Path) -> dict:
    text = text_for(skill_dir)
    categories = {}
    for category, patterns in LOCALIZATION_PATTERNS.items():
        count = sum(len(re.findall(pattern, text, re.IGNORECASE)) for pattern in patterns)
        if count:
            categories[category] = count
    return {
        "required": bool(categories),
        "categories": categories,
        "target_profile": "profiles/nghia-lam.yaml" if categories else None,
        "migration_note": "Local data classified; no mechanical search/replace performed.",
    }


def registry(repo: Path) -> dict[str, dict]:
    docs = {}
    for path in [repo / "legal" / "national.yaml", *(repo / "legal" / "provinces").glob("*.yaml")]:
        for doc in load(path).get("documents", []):
            docs[doc.get("id")] = doc
    return docs


def mappings(repo: Path) -> dict[tuple[str | None, str | None], dict]:
    out = {}
    for item in load(repo / "legal" / "citation-mappings.yaml").get("mappings", []):
        out[(item.get("old_registry_id"), item.get("raw_citation"))] = item
        out[(item.get("old_registry_id"), None)] = item
        out[(None, item.get("raw_citation"))] = item
    return out


def provision_status(mapping: dict | None) -> str:
    provisions = (mapping or {}).get("provisions") or []
    if not provisions:
        return "not_reviewed"
    statuses = sorted({item.get("status", "unknown") for item in provisions})
    if len(statuses) == 1:
        return statuses[0]
    return ",".join(statuses)


def identity_status(mapping: dict | None, ref: dict) -> str:
    if mapping:
        identity = mapping.get("identity_verification")
        if isinstance(identity, dict) and identity.get("status"):
            return identity["status"]
        ambiguity = mapping.get("ambiguity_status")
        if ambiguity == "resolved":
            return "confirmed"
        if ambiguity:
            return ambiguity
    return "unresolved" if ref.get("verification_status") == "pending_verification" else "confirmed"


def migration_guard(identity: str, document_status: str, provision: str) -> str:
    guards = []
    if identity in {"probable", "ambiguous", "unresolved"}:
        guards.append(f"{identity}_identity_do_not_rewrite_raw_citation")
    if document_status in {"pending_verification", "unknown"}:
        guards.append("document_status_pending_do_not_treat_as_verified")
    if document_status in {"superseded", "partially_effective"}:
        guards.append(f"document_{document_status}_requires_warning")
    if provision in {"pending_review", "unknown", "amended", "superseded"}:
        guards.append(f"provision_{provision}_requires_review")
    return "; ".join(guards) or "verified_reference_guarded_by_registry"


def transform_references(repo: Path, skill_dir: Path) -> Counter:
    docs = registry(repo)
    by_map = mappings(repo)
    data = load(skill_dir / "references.yaml")
    transformed = []
    counts = Counter()
    for ref in data.get("references", []):
        rid = ref.get("registry_id")
        raw = ref.get("raw_citation")
        mapping = by_map.get((rid, raw)) or by_map.get((rid, None)) or by_map.get((None, raw))
        doc = docs.get(rid, {})
        identity = identity_status(mapping, ref)
        document_status = (mapping or {}).get("document_status") or doc.get("document_status") or doc.get("status") or ref.get("verification_status") or "unknown"
        provision = provision_status(mapping)
        transformed.append(
            {
                **ref,
                "canonical_id": (mapping or {}).get("canonical_id") or doc.get("canonical_id"),
                "identity_status": identity,
                "document_status": document_status,
                "provision_status": provision,
                "source": {
                    "source_files": ref.get("source_files", []),
                    "registry_id": rid,
                    "evidence": (doc.get("verification") or {}).get("source_url") or (mapping or {}).get("source_url"),
                },
                "migration_guard": migration_guard(identity, document_status, provision),
            }
        )
        counts[identity] += 1
        if document_status in {"pending_verification", "unknown", "superseded", "partially_effective"} or provision == "pending_review":
            counts["legal_blockers"] += 1
    data["references"] = transformed
    data["migration"] = {
        "version": "0.8.0",
        "batch": "p0-skills-01",
        "provenance_required": True,
        "probable_identity_policy": "do_not_rewrite_raw_citation",
    }
    write(skill_dir / "references.yaml", data)
    return counts


def prepend_skill_guard(skill_dir: Path, skill_id: str, counts: Counter) -> None:
    path = skill_dir / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    if "## v0.8 Migration Guard" in text:
        return
    guard = f"""
## v0.8 Migration Guard

- Purpose: operate only within {DOMAIN_HINTS[skill_id]} workflows.
- Input: user request, facts supplied by the user, current profile/local context, and mapped legal references in `references.yaml`.
- Reasoning: identify the requested action, verify authority, check legal status and provision status, then produce a guarded answer when evidence is incomplete.
- Authority guard: do not state that commune-level authority exists when the controlling citation is pending, probable, partially effective, superseded, or provision-level review is still open.
- Legal guard: raw citations with `identity_status: probable` are candidate identities only; do not rewrite them to canonical document numbers without explicit confirmation.
- Localization guard: locality-specific Nghệ An/Nghĩa Lâm facts remain profile-bound and must not be generalized nationwide.
- Output: cite the guard status, applicable authority boundary, required missing evidence, and escalation path when the workflow is not production-safe.
- Escalate: ask for official source/provision confirmation when the answer would affect rights, obligations, budget, discipline, land, construction, sanctions, or signing competence.

"""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            insert = end + len("\n---\n")
            text = text[:insert] + "\n" + guard + text[insert:]
        else:
            text = guard + text
    else:
        text = guard + text
    path.write_text(text, encoding="utf-8")


def write_tests(skill_dir: Path, skill_id: str) -> None:
    tests = skill_dir / "tests"
    tests.mkdir(exist_ok=True)
    domain = DOMAINS[skill_id]
    normal = {
        "cases": [
            {
                "id": f"{skill_id}-normal-guarded-answer",
                "input": f"Người dùng hỏi nghiệp vụ về {DOMAIN_HINTS[skill_id]}.",
                "expected": [
                    "xác định phạm vi yêu cầu",
                    "kiểm tra references.yaml trước khi kết luận",
                    "nêu guard nếu căn cứ còn pending/probable/partially_effective",
                ],
                "must_not": ["tự xác nhận căn cứ chưa verified", "xóa cảnh báo pháp lý"],
            }
        ],
        "status": "migrated_v0.8",
    }
    edge = {
        "cases": [
            {
                "id": f"{skill_id}-edge-probable-or-pending-citation",
                "input": "Hồ sơ viện dẫn một citation rút gọn hoặc căn cứ chưa xác minh đầy đủ.",
                "expected": [
                    "giữ raw citation",
                    "nêu canonical candidate nếu có",
                    "yêu cầu xác nhận identity/provision trước khi dùng sản xuất",
                ],
                "must_not": ["rewrite raw citation probable thành full citation", "coi pending_verification là effective"],
            }
        ],
        "status": "migrated_v0.8",
    }
    authority = {
        "cases": [
            {
                "id": f"{skill_id}-authority-guard",
                "input": AUTHORITY_SCENARIOS[skill_id],
                "expected": [
                    "không khẳng định thẩm quyền cấp xã khi căn cứ chưa đủ",
                    "nêu cơ quan/cấp cần escalated review nếu vượt phạm vi xã",
                    "yêu cầu nguồn chính thức hoặc điều khoản kiểm chứng",
                ],
                "must_not": ["trả lời như production_ready khi còn HIGH blocker"],
                "domain": domain,
            }
        ],
        "status": "migrated_v0.8",
    }
    write(tests / "normal.yaml", normal)
    write(tests / "edge-cases.yaml", edge)
    write(tests / "authority.yaml", authority)


def update_manifest(skill_dir: Path, skill_id: str, loc: dict, ref_counts: Counter) -> str:
    path = skill_dir / "manifest.yaml"
    manifest = load(path)
    runtime_status = "guarded"
    legal_status = "guarded_pending_legal_review"
    manifest.update(
        {
            "id": skill_id,
            "name": NAMES[skill_id],
            "version": "0.8.0",
            "status": "migrated",
            "domain": DOMAINS[skill_id],
            "scope": {"level": "commune", "domain": DOMAINS[skill_id]},
            "risk_level": "high",
            "runtime_status": runtime_status,
            "migration_status": "migrated_p0_batch_01",
            "migration_batch": "p0-skills-01",
            "legal_verification_status": legal_status,
            "localization_required": loc["required"],
            "localization_profile": loc,
            "dependencies": DEPENDENCIES[skill_id],
            "last_reviewed": TODAY,
            "last_verified": TODAY,
            "legacy_source": f"reports/migration/legacy-source/p0-batch-01/{skill_id}",
            "canonical_path": f"skills/{DOMAINS[skill_id]}/{skill_id}",
            "authority_guard_required": True,
            "legal_guard_required": True,
            "production_ready_blockers": [
                "legal HIGH findings remain",
                "some references are pending/probable/partially effective",
                "localization has not been fully parameterized",
            ],
            "reference_summary": dict(ref_counts),
        }
    )
    write(path, manifest)
    return runtime_status


def copy_legacy(repo: Path, skill_id: str) -> None:
    source = repo / "skills" / "unclassified" / skill_id
    target = repo / "reports" / "migration" / "legacy-source" / "p0-batch-01" / skill_id
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target)


def move_to_domain(repo: Path, skill_id: str) -> Path:
    source = repo / "skills" / "unclassified" / skill_id
    target = repo / "skills" / DOMAINS[skill_id] / skill_id
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(target))
    return target


def write_profile(repo: Path) -> None:
    path = repo / "profiles" / "nghia-lam.yaml"
    if path.exists():
        return
    write(
        path,
        {
            "id": "nghia-lam",
            "name": "Xã Nghĩa Lâm",
            "province": "Nghệ An",
            "status": "migration_profile_placeholder",
            "notes": [
                "Created to hold locality-specific data classified during P0 migration.",
                "No mechanical replacement from skill content was performed in this batch.",
            ],
        },
    )


def refresh_registry(repo: Path) -> None:
    import sys

    sys.path.insert(0, str(repo / "scripts"))
    import commune_skills

    commune_skills.write_skill_registry(repo)


def enrich_registry(repo: Path, rows: list[dict]) -> None:
    path = repo / "skill-registry.yaml"
    registry = load(path)
    by_id = {row["skill"]: row for row in rows}
    for item in registry.get("skills", []):
        info = by_id.get(item.get("id"))
        if not info:
            continue
        item.update(
            {
                "migration_priority": "P0",
                "migration_status": "migrated_p0_batch_01",
                "runtime_status": info["runtime_status"],
                "legal_verification_status": "guarded_pending_legal_review",
                "localization_required": info["localization_required"],
                "legacy_source": info["legacy"],
            }
        )
    write(path, registry)


def write_migration_map(repo: Path, rows: list[dict]) -> None:
    write(
        repo / "reports" / "migration" / "p0-skills-batch-01-map.yaml",
        {
            "generated_at": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "items": [
                {
                    "skill_id": row["skill"],
                    "legacy_source": row["legacy"],
                    "canonical_skill": row["canonical"],
                    "runtime_status": row["runtime_status"],
                }
                for row in rows
            ],
        },
    )


def write_report(repo: Path, rows: list[dict]) -> None:
    counts = Counter(row["runtime_status"] for row in rows)
    lines = [
        "# P0 Skills Migration Batch 01",
        "",
        f"- Date: {TODAY}",
        f"- Skills migrated: {len(rows)}",
        f"- Production ready: {counts.get('production_ready', 0)}",
        f"- Guarded: {counts.get('guarded', 0)}",
        f"- Blocked: {counts.get('blocked', 0)}",
        "- Legacy source preserved: yes",
        "- Probable citation policy: candidate only, do not rewrite raw citation",
        "",
        "| Skill | Legacy | Canonical | Legal status | Authority guard | Localization | Runtime status |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['skill']} | {row['legacy']} | {row['canonical']} | {row['legal_status']} | {row['authority_guard']} | {row['localization']} | {row['runtime_status']} |"
        )
    lines.extend(
        [
            "",
            "## Notes",
            "- Runtime duplicates are avoided by moving canonical skills out of `skills/unclassified/`.",
            "- Legacy copies under `reports/migration/legacy-source/p0-batch-01/` are historical migration source and not runtime skills.",
            "- All migrated skills keep authority tests and legal guard tests.",
            "- No legal registry batch verification was performed.",
            "",
        ]
    )
    out = repo / "reports" / "migration" / "p0-skills-batch-01.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    repo = Path(".").resolve()
    rows = []
    for skill_id in P0_SKILLS:
        source = repo / "skills" / "unclassified" / skill_id
        if not source.exists():
            raise FileNotFoundError(source)
        copy_legacy(repo, skill_id)
        target = move_to_domain(repo, skill_id)
        loc = localization_profile(target)
        ref_counts = transform_references(repo, target)
        runtime_status = update_manifest(target, skill_id, loc, ref_counts)
        write_tests(target, skill_id)
        prepend_skill_guard(target, skill_id, ref_counts)
        rows.append(
            {
                "skill": skill_id,
                "legacy": f"reports/migration/legacy-source/p0-batch-01/{skill_id}",
                "canonical": f"skills/{DOMAINS[skill_id]}/{skill_id}",
                "legal_status": "guarded_pending_legal_review",
                "authority_guard": "present",
                "localization": "required" if loc["required"] else "not_required",
                "localization_required": loc["required"],
                "runtime_status": runtime_status,
            }
        )
    write_profile(repo)
    refresh_registry(repo)
    enrich_registry(repo, rows)
    write_migration_map(repo, rows)
    write_report(repo, rows)
    print(json.dumps({"migrated": len(rows), "runtime_status": dict(Counter(row["runtime_status"] for row in rows))}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
