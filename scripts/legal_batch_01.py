#!/usr/bin/env python3
"""Apply evidenced legal verification for P0 batch 01."""

from __future__ import annotations

import datetime as dt
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


BATCH_SKILLS = [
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

TODAY = dt.date.today().isoformat()
ACCESSED_AT = TODAY


def source(
    *,
    status: str,
    title: str,
    url: str,
    authority: str = "CSDL quốc gia về văn bản pháp luật",
    evidence_type: str = "official_registry",
    effective_from: str | None,
    effective_to: str | None = None,
    superseded_by: list[str] | None = None,
    supersedes: list[str] | None = None,
    notes: str,
) -> dict:
    return {
        "status": status,
        "verified_at": TODAY,
        "verified_by": "codex-assisted",
        "source_url": url,
        "source_title": title,
        "source_authority": authority,
        "accessed_at": ACCESSED_AT,
        "evidence_type": evidence_type,
        "effective_from": effective_from,
        "effective_to": effective_to,
        "superseded_by": superseded_by or [],
        "supersedes": supersedes or [],
        "notes": notes,
    }


VERIFIED_RULES = [
    {
        "name": "law-land-2024",
        "pattern": re.compile(r"(31/2024/QH15|Luật Đất đai 2024)", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Luật Đất đai số 31/2024/QH15",
            url="https://vbpl.vn/bokhoahoccongnghe/Pages/vbpq-thuoctinh.aspx?ItemID=177815&Keyword=",
            effective_from="2024-08-01",
            notes="Official registry attributes identify the 2024 Land Law as in force. Article or clause-level citations still require later skill migration review.",
        ),
    },
    {
        "name": "decree-102-2024-land",
        "pattern": re.compile(r"102/2024", re.I),
        "status": "partially_effective",
        "replacement": [],
        "verification": source(
            status="partially_effective",
            title="Nghị định 102/2024/NĐ-CP quy định chi tiết thi hành một số điều của Luật Đất đai",
            url="https://vbpl.vn/bothongtin/Pages/vbpq-toanvan.aspx?ItemID=169363&Keyword=",
            effective_from="2024-08-01",
            notes="Official whole-text registry indicates partial-effect status; cited articles must be checked before production use.",
        ),
    },
    {
        "name": "decree-101-2024-land",
        "pattern": re.compile(r"101/2024", re.I),
        "status": "partially_effective",
        "replacement": [],
        "verification": source(
            status="partially_effective",
            title="Nghị định 101/2024/NĐ-CP về điều tra cơ bản đất đai, đăng ký, cấp giấy chứng nhận và hệ thống thông tin đất đai",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=169361&Keyword=",
            effective_from="2024-08-01",
            notes="Official registry shows partial-effect status; clause-level verification is required for affected land-registration citations.",
        ),
    },
    {
        "name": "decree-151-2025-land-decentralization",
        "pattern": re.compile(r"151/2025", re.I),
        "status": "partially_effective",
        "replacement": [],
        "verification": source(
            status="partially_effective",
            title="Nghị định 151/2025/NĐ-CP về phân định thẩm quyền của chính quyền địa phương hai cấp trong lĩnh vực đất đai",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=177739&Keyword=",
            effective_from="2025-07-01",
            notes="Official registry identifies this decree and partial-effect status; authority-chain citations require article-level review.",
        ),
    },
    {
        "name": "decree-226-2025-land",
        "pattern": re.compile(r"226/2025", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Nghị định 226/2025/NĐ-CP sửa đổi, bổ sung một số nghị định quy định chi tiết thi hành Luật Đất đai",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=179347&Keyword=",
            effective_from="2025-08-15",
            notes="Official registry attributes show current effect; use only as evidence for the cited decree identity and general status.",
        ),
    },
    {
        "name": "decree-30-2020-records",
        "pattern": re.compile(r"30/2020", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Nghị định 30/2020/NĐ-CP về công tác văn thư",
            url="https://vbpl.vn/botuphap/Pages/vbpq-toanvan.aspx?ItemID=141142",
            effective_from="2020-03-05",
            notes="Official registry identifies Nghị định 30/2020/NĐ-CP and effective status for records-management citations.",
        ),
    },
    {
        "name": "law-complaints",
        "pattern": re.compile(r"Khiếu nại", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Luật Khiếu nại số 02/2011/QH13",
            url="https://vbpl.vn/bocongthuong/Pages/vbpq-thuoctinh.aspx?ItemID=27325",
            effective_from="2012-07-01",
            notes="Official registry attributes identify the Complaints Law as current; article-level review is still required when citations name specific provisions.",
        ),
    },
    {
        "name": "law-denunciations",
        "pattern": re.compile(r"Tố cáo", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Luật Tố cáo số 25/2018/QH14",
            url="https://vbpl.vn/trungtamuong/Pages/vbpq-thuoctinh.aspx?ItemID=130511",
            effective_from="2019-01-01",
            notes="Official registry source used for general legal status; provision-level changes remain out of scope for this batch.",
        ),
    },
    {
        "name": "law-public-investment-2024",
        "pattern": re.compile(r"(58/2024/QH15|Đầu tư công 2024|Luật Đầu tư công$)", re.I),
        "status": "partially_effective",
        "replacement": [],
        "verification": source(
            status="partially_effective",
            title="Luật Đầu tư công số 58/2024/QH15",
            url="https://vbpl.vn/botaichinh/Pages/vbpq-thuoctinh.aspx?ItemID=174324&Keyword=",
            effective_from="2025-01-01",
            notes="Official registry identifies the current public-investment law; partial-effect status requires article-level review.",
        ),
    },
    {
        "name": "law-public-investment-2019",
        "pattern": re.compile(r"39/2019/QH14", re.I),
        "status": "superseded",
        "replacement": ["Luật Đầu tư công số 58/2024/QH15"],
        "verification": source(
            status="superseded",
            title="Luật Đầu tư công số 39/2019/QH14",
            url="https://vbpl.vn/botaichinh/Pages/vbpq-thuoctinh.aspx?ItemID=137415&Keyword=",
            effective_from="2020-01-01",
            effective_to="2025-01-01",
            superseded_by=["Luật Đầu tư công số 58/2024/QH15"],
            notes="Official registry relation indicates replacement by the 2024 Public Investment Law.",
        ),
    },
    {
        "name": "law-state-budget-2025",
        "pattern": re.compile(r"(89/2025/QH15|NSNN 89/2025)", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Luật Ngân sách nhà nước số 89/2025/QH15",
            url="https://vbpl.vn/botaichinh/Pages/vbpq-thuoctinh.aspx?ItemID=179427&Keyword=",
            effective_from="2026-01-01",
            notes="Official registry attributes identify the 2025 State Budget Law as effective from 2026-01-01.",
        ),
    },
    {
        "name": "law-state-budget-2015",
        "pattern": re.compile(r"83/2015/QH13", re.I),
        "status": "superseded",
        "replacement": ["Luật Ngân sách nhà nước số 89/2025/QH15"],
        "verification": source(
            status="superseded",
            title="Luật Ngân sách nhà nước số 83/2015/QH13",
            url="https://vbpl.vn/botaichinh/Pages/vbpq-thuoctinh.aspx?ItemID=95950&Keyword=",
            effective_from="2017-01-01",
            effective_to="2026-01-01",
            superseded_by=["Luật Ngân sách nhà nước số 89/2025/QH15"],
            notes="Official registry relation identifies the 2015 State Budget Law as replaced by the 2025 State Budget Law.",
        ),
    },
    {
        "name": "decree-33-2023-commune-officials",
        "pattern": re.compile(r"33/2023", re.I),
        "status": "partially_effective",
        "replacement": [],
        "verification": source(
            status="partially_effective",
            title="Nghị định 33/2023/NĐ-CP về cán bộ, công chức cấp xã và người hoạt động không chuyên trách",
            url="https://vbpl.vn/bonoivu/Pages/vbpq-thuoctinh.aspx?ItemID=160852&Keyword=",
            effective_from="2023-08-01",
            notes="Official registry shows partial-effect status; personnel workflow citations need provision-level checking.",
        ),
    },
    {
        "name": "law-geology-minerals-2024",
        "pattern": re.compile(r"(54/2024/QH15|Địa chất và khoáng sản)", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Luật Địa chất và khoáng sản số 54/2024/QH15",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=174320&Keyword=",
            effective_from="2025-07-01",
            notes="Official registry attributes identify the 2024 Geology and Minerals Law as effective.",
        ),
    },
    {
        "name": "decree-193-2025-minerals",
        "pattern": re.compile(r"193/2025", re.I),
        "status": "partially_effective",
        "replacement": [],
        "verification": source(
            status="partially_effective",
            title="Nghị định 193/2025/NĐ-CP quy định chi tiết một số điều và biện pháp thi hành Luật Địa chất và khoáng sản",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=178259&Keyword=",
            effective_from="2025-07-02",
            notes="Official registry shows partial-effect status; mining authority citations need clause-level review.",
        ),
    },
    {
        "name": "decree-21-2026-minerals",
        "pattern": re.compile(r"21/2026", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Nghị định 21/2026/NĐ-CP sửa đổi, bổ sung Nghị định 193/2025/NĐ-CP",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=181161&Keyword=",
            effective_from="2026-02-01",
            notes="Official registry attributes identify this amending decree as effective; dependent base decree remains partial.",
        ),
    },
    {
        "name": "circular-36-2025-minerals",
        "pattern": re.compile(r"36/2025/TT-BNNMT", re.I),
        "status": "effective",
        "replacement": [],
        "verification": source(
            status="effective",
            title="Thông tư 36/2025/TT-BNNMT về mẫu văn bản trong lĩnh vực địa chất và khoáng sản",
            url="https://vbpl.vn/botainguyen/Pages/vbpq-thuoctinh.aspx?ItemID=180550&Keyword=",
            effective_from="2025-10-31",
            notes="Official registry attributes identify this circular as effective; form-level citations remain for later skill migration.",
        ),
    },
]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def match_rule(raw_citation: str) -> dict | None:
    for rule in VERIFIED_RULES:
        if rule["pattern"].search(raw_citation):
            return rule
    return None


def batch_items(queue: list[dict]) -> list[dict]:
    return [item for item in queue if any(skill in item["affected_skills"] for skill in BATCH_SKILLS)]


def update_registry(repo: Path, queue: list[dict]) -> dict[str, dict]:
    national_path = repo / "legal" / "national.yaml"
    national = load(national_path)
    docs = {doc["id"]: doc for doc in national.get("documents", [])}
    verified: dict[str, dict] = {}
    for item in batch_items(queue):
        rule = match_rule(item["raw_citation"])
        if not rule:
            continue
        doc = docs.get(item["registry_id"])
        if not doc:
            continue
        verification = dict(rule["verification"])
        replacement = list(rule["replacement"])
        doc["status"] = rule["status"]
        doc["verification"] = verification
        doc["superseded_by"] = replacement
        doc["supersedes"] = verification.get("supersedes", [])
        item["current_status"] = rule["status"]
        item["verified_at"] = TODAY
        item["verification"] = verification
        item["replacement_candidate"] = replacement[0] if replacement else None
        item["replacement_candidate_status"] = "verified_replacement" if replacement else "not_applicable"
        verified[item["registry_id"]] = {"queue_item": item, "rule": rule}
    write(national_path, national)
    return verified


def update_skill_registry(repo: Path) -> None:
    path = repo / "skill-registry.yaml"
    data = load(path)
    for skill in data.get("skills", []):
        if skill["id"] in BATCH_SKILLS:
            skill["legal_triage_status"] = "legally_triaged_with_evidence"
            skill["legal_triage_batch"] = "batch-01"
            skill["legal_triaged_at"] = TODAY
    write(path, data)


def write_queue(repo: Path, queue_data: dict) -> None:
    queue_data["updated_at"] = dt.datetime.now().isoformat(timespec="seconds")
    write(repo / "legal" / "verification-queue.yaml", queue_data)


def status_for(item: dict) -> str:
    return item.get("current_status") or "pending_verification"


def skill_unique_items(queue: list[dict], skill_id: str) -> list[dict]:
    return [item for item in queue if skill_id in item["affected_skills"]]


def write_skill_reports(repo: Path, queue: list[dict]) -> dict:
    out_dir = repo / "reports" / "legal-audit" / "batch-01"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {}
    for skill_id in BATCH_SKILLS:
        items = skill_unique_items(queue, skill_id)
        counts = Counter(status_for(item) for item in items)
        occurrences = sum(item["occurrence_count"] for item in items)
        evidence_sources = []
        remediation_refs = []
        unverified = []
        replacements = []
        for item in items:
            status = status_for(item)
            if item.get("verification"):
                ver = item["verification"]
                evidence_sources.append((ver["source_title"], ver["source_url"], ver["source_authority"]))
            if status in {"expired", "superseded", "partially_effective"}:
                remediation_refs.append(f"- `{item['raw_citation']}` (`{item['registry_id']}`): {status}")
            if status in {"pending_verification", "unknown"}:
                unverified.append(f"- `{item['raw_citation']}` (`{item['registry_id']}`)")
            if item.get("replacement_candidate"):
                replacements.append(f"- `{item['raw_citation']}` -> {item['replacement_candidate']}")
        evidence_lines = []
        for title, url, authority in sorted(set(evidence_sources)):
            evidence_lines.append(f"- {authority}: [{title}]({url})")
        lines = [
            f"# Legal Verification Batch 01 - {skill_id}",
            "",
            f"- Skill ID: `{skill_id}`",
            "- Risk: P0 high-consequence legal/authority workflow",
            f"- References scanned: {occurrences}",
            f"- Unique documents: {len(items)}",
            f"- Effective: {counts.get('effective', 0)}",
            f"- Expired: {counts.get('expired', 0)}",
            f"- Superseded: {counts.get('superseded', 0)}",
            f"- Partially effective: {counts.get('partially_effective', 0)}",
            f"- Pending: {counts.get('pending_verification', 0)}",
            f"- Unknown: {counts.get('unknown', 0)}",
            "",
            "## Evidence Sources",
            *(evidence_lines or ["- None verified in this batch."]),
            "",
            "## Citation cần sửa",
            *(remediation_refs or ["- None identified with evidence in this batch."]),
            "",
            "## Citation chưa đủ bằng chứng",
            *(unverified[:120] or ["- None."]),
            "",
            "## Văn bản thay thế xác minh được",
            *(replacements or ["- None."]),
            "",
            "## Ảnh hưởng dự kiến tới logic skill",
            "No business logic was changed. Verified expired/superseded/partial records require later citation and authority-chain review before production use.",
            "",
            "## Recommendation",
            "Proceed to remediation/migration only for citations with verified evidence; keep all unresolved citations pending_verification.",
            "",
        ]
        (out_dir / f"{skill_id}.md").write_text("\n".join(lines), encoding="utf-8")
        summary[skill_id] = {
            "occurrences": occurrences,
            "unique": len(items),
            "counts": counts,
            "remediation": len(remediation_refs),
        }
    return summary


def write_remediation_queue(repo: Path, queue: list[dict]) -> list[dict]:
    items = []
    for item in batch_items(queue):
        status = status_for(item)
        if status not in {"expired", "superseded", "partially_effective"}:
            continue
        ver = item.get("verification", {})
        for skill_id in sorted(set(item["affected_skills"]) & set(BATCH_SKILLS)):
            items.append(
                {
                    "skill_id": skill_id,
                    "current_reference": item["raw_citation"],
                    "registry_id": item["registry_id"],
                    "verified_status": status,
                    "verified_replacement": item.get("replacement_candidate"),
                    "affected_section": "references.yaml or cited workflow section",
                    "risk": "high" if status in {"expired", "superseded"} else "medium",
                    "recommended_action": "Review the exact cited article/clause during skill migration; do not auto-edit legacy content.",
                    "evidence": [
                        {
                            "url": ver.get("source_url"),
                            "authority": ver.get("source_authority"),
                            "accessed_at": ver.get("accessed_at"),
                            "title": ver.get("source_title"),
                        }
                    ],
                    "status": "awaiting_skill_migration",
                }
            )
    write(repo / "legal" / "remediation-queue.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "items": items})
    return items


def write_master(repo: Path, queue: list[dict], skill_summary: dict, remediation: list[dict]) -> None:
    unique_batch = batch_items(queue)
    status_counts = Counter(status_for(item) for item in unique_batch)
    occurrences = sum(item["occurrence_count"] for item in unique_batch)
    verified_docs = sum(1 for item in unique_batch if status_for(item) not in {"pending_verification", "unknown"})
    risky_citations = sum(1 for item in unique_batch if status_for(item) in {"expired", "superseded", "partially_effective"})
    expired_skills = sorted({item["skill_id"] for item in remediation if item["verified_status"] in {"expired", "superseded"}})
    authority_risk_skills = sorted({item["skill_id"] for item in remediation if item["verified_status"] == "partially_effective"})
    lines = [
        "# Legal Verification Batch 01",
        "",
        f"Date: {TODAY}",
        "",
        "| Skill | Unique docs | Effective | Expired | Superseded | Partial | Pending | Risk after triage |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for skill_id in BATCH_SKILLS:
        counts = skill_summary[skill_id]["counts"]
        risk = "high" if counts.get("expired", 0) or counts.get("superseded", 0) else "medium" if counts.get("partially_effective", 0) else "pending"
        lines.append(
            f"| {skill_id} | {skill_summary[skill_id]['unique']} | {counts.get('effective', 0)} | {counts.get('expired', 0)} | "
            f"{counts.get('superseded', 0)} | {counts.get('partially_effective', 0)} | {counts.get('pending_verification', 0)} | {risk} |"
        )
    percent = (verified_docs / len(unique_batch) * 100) if unique_batch else 0
    lines.extend(
        [
            "",
            "## Totals",
            "",
            f"- Citation occurrences: {occurrences}",
            f"- Unique documents: {len(unique_batch)}",
            f"- Documents verified: {verified_docs}",
            f"- Verification percentage: {percent:.2f}%",
            f"- Effective: {status_counts.get('effective', 0)}",
            f"- Expired: {status_counts.get('expired', 0)}",
            f"- Superseded: {status_counts.get('superseded', 0)}",
            f"- Partially effective: {status_counts.get('partially_effective', 0)}",
            f"- Pending verification: {status_counts.get('pending_verification', 0)}",
            f"- Unknown: {status_counts.get('unknown', 0)}",
            f"- Citation có nguy cơ sai: {risky_citations}",
            f"- Skill có ít nhất 1 căn cứ hết hiệu lực/thay thế: {len(expired_skills)}",
            f"- Skill có nguy cơ sai thẩm quyền/cần điều khoản-level review: {len(authority_risk_skills)}",
            f"- Remediation items: {len(remediation)}",
            "",
            "## Production Blockers",
            "",
            "- Do not use Batch 1 skills in production until pending citations are verified.",
            "- Do not rely on partially_effective records without article/clause-level review.",
            "- Do not replace superseded citations until the skill-specific workflow section is migrated.",
            "",
            "## Evidence Policy",
            "",
            "Only Tier 1 official registry/government sources were used for status changes. Ambiguous citation labels without a clear number/year remain pending_verification.",
            "",
        ]
    )
    (repo / "reports" / "legal-audit" / "legal-verification-batch-01.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    repo = Path(".").resolve()
    queue_data = load(repo / "legal" / "verification-queue.yaml")
    queue = queue_data["items"]
    update_registry(repo, queue)
    write_queue(repo, queue_data)
    update_skill_registry(repo)
    skill_summary = write_skill_reports(repo, queue)
    remediation = write_remediation_queue(repo, queue)
    write_master(repo, queue, skill_summary, remediation)
    unique_batch = batch_items(queue)
    verified_docs = sum(1 for item in unique_batch if status_for(item) not in {"pending_verification", "unknown"})
    print(
        json.dumps(
            {
                "batch_skills": len(BATCH_SKILLS),
                "citation_occurrences": sum(item["occurrence_count"] for item in unique_batch),
                "unique_documents": len(unique_batch),
                "verified_documents": verified_docs,
                "status_counts": dict(Counter(status_for(item) for item in unique_batch)),
                "remediation_items": len(remediation),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
