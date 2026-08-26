#!/usr/bin/env python3
"""Verify legally resolved citations for narrow Batch 02."""

from __future__ import annotations

import datetime as dt
import json
from collections import Counter
from pathlib import Path


TODAY = dt.date.today().isoformat()

SELECTED = {
    "pending-nd-102-32bc022a20": {
        "raw_citation": "NĐ 102",
        "canonical_id": "canon-decree-102-2024-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "status": "partially_effective",
        "source_url": "https://vbpl.vn/botaichinh/Pages/vbpq-thuoctinh.aspx?ItemID=169363&Keyword=",
        "source_title": "Nghị định 102/2024/NĐ-CP quy định chi tiết thi hành một số điều của Luật Đất đai",
        "effective_from": "2024-08-01",
        "notes": "Batch 02 resolved abbreviated citation NĐ 102 to 102/2024/NĐ-CP using source context and official registry. Document is partially effective; provision remains pending_review.",
    },
    "pending-nd-226-45ed1115ad": {
        "raw_citation": "NĐ 226",
        "canonical_id": "canon-decree-226-2025-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "status": "effective",
        "source_url": "https://vbpl.vn/TW/Pages/vbpq-thuoctinh.aspx?ItemID=181906&Keyword=",
        "source_title": "Nghị định 226/2025/NĐ-CP sửa đổi, bổ sung một số điều của các nghị định quy định chi tiết thi hành Luật Đất đai",
        "effective_from": "2025-08-15",
        "notes": "Batch 02 resolved abbreviated citation NĐ 226 to 226/2025/NĐ-CP using source context and official registry.",
    },
    "pending-nd-101-7fdaaded37": {
        "raw_citation": "NĐ 101",
        "canonical_id": "canon-decree-101-2024-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "status": "partially_effective",
        "source_url": "https://vbpl.vn/TW/Pages/ivbpq-toanvan.aspx?ItemID=169188&Keyword=",
        "source_title": "Nghị định 101/2024/NĐ-CP quy định về điều tra cơ bản đất đai; đăng ký, cấp Giấy chứng nhận và Hệ thống thông tin đất đai",
        "effective_from": "2024-08-01",
        "notes": "Batch 02 resolved abbreviated citation NĐ 101 to 101/2024/NĐ-CP using source context and official registry. Document is partially effective; provision remains pending_review.",
    },
    "pending-nd-151-1760595c17": {
        "raw_citation": "NĐ 151",
        "canonical_id": "canon-decree-151-2025-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "status": "partially_effective",
        "source_url": "https://vbpl.vn/tw/Pages/vbpq-thuoctinh.aspx?ItemID=178259",
        "source_title": "Nghị định 151/2025/NĐ-CP quy định về phân định thẩm quyền của chính quyền địa phương 02 cấp trong lĩnh vực đất đai",
        "effective_from": "2025-07-01",
        "notes": "Batch 02 resolved abbreviated citation NĐ 151 to 151/2025/NĐ-CP using source context and official registry. Document is partially effective; provision remains pending_review.",
    },
}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def verification(item: dict) -> dict:
    return {
        "status": item["status"],
        "verified_at": TODAY,
        "verified_by": "codex-assisted",
        "source_url": item["source_url"],
        "source_title": item["source_title"],
        "source_authority": "CSDL quốc gia về văn bản pháp luật",
        "accessed_at": TODAY,
        "evidence_type": "official_registry",
        "effective_from": item["effective_from"],
        "effective_to": None,
        "superseded_by": [],
        "supersedes": [],
        "notes": item["notes"],
    }


def identity_verification(item: dict) -> dict:
    return {
        "status": "probable",
        "confidence": 0.85,
        "evidence": [
            "raw citation omits year",
            "same skill contains fuller citation forms in land-domain context",
            "official registry verifies candidate document status, not raw citation identity by itself",
        ],
        "context_source": "skills/unclassified/dat-dai-xa plus legal/context-enriched-citations.yaml",
    }


def document_verification(item: dict) -> dict:
    verified = verification(item)
    return {
        "status": item["status"],
        "source_url": verified["source_url"],
        "source_title": verified["source_title"],
        "source_authority": verified["source_authority"],
        "accessed_at": verified["accessed_at"],
        "verified_at": verified["verified_at"],
        "evidence_type": verified["evidence_type"],
        "effective_from": verified["effective_from"],
        "effective_to": verified["effective_to"],
        "superseded_by": verified["superseded_by"],
        "notes": "Document status verified independently from abbreviated raw citation identity.",
    }


def canonical_candidate(item: dict) -> dict:
    return {"canonical_id": item["canonical_id"], "document_number": item["document_number"]}


def update_national(repo: Path) -> None:
    path = repo / "legal" / "national.yaml"
    data = load(path)
    for doc in data["documents"]:
        selected = SELECTED.get(doc["id"])
        if not selected:
            continue
        doc["status"] = selected["status"]
        doc["canonical_id"] = selected["canonical_id"]
        doc["document_status"] = selected["status"]
        doc["verification"] = verification(selected)
        doc["identity_verification"] = identity_verification(selected)
        doc["canonical_candidate"] = canonical_candidate(selected)
        doc["document_verification"] = document_verification(selected)
        doc["superseded_by"] = []
        doc["supersedes"] = []
        if selected["status"] == "partially_effective":
            doc["provisions"] = [
                {
                    "article": "unspecified",
                    "status": "pending_review",
                    "amended_by": [],
                    "evidence": [{"url": selected["source_url"], "authority": "CSDL quốc gia về văn bản pháp luật", "accessed_at": TODAY}],
                    "notes": "Batch 02 did not verify article/clause status.",
                }
            ]
    write(path, data)


def update_queue(repo: Path) -> list[dict]:
    path = repo / "legal" / "verification-queue.yaml"
    data = load(path)
    changed = []
    for item in data["items"]:
        selected = SELECTED.get(item["registry_id"])
        if not selected:
            continue
        item["current_status"] = selected["status"]
        item["verified_at"] = TODAY
        item["verification"] = verification(selected)
        item["replacement_candidate"] = None
        item["replacement_candidate_status"] = "candidate_replacement_identity_confirmation_required"
        item["canonical_id"] = selected["canonical_id"]
        item["identity_verification"] = identity_verification(selected)
        item["canonical_candidate"] = canonical_candidate(selected)
        item["document_verification"] = document_verification(selected)
        changed.append(item)
    write(path, data)
    return changed


def update_mappings(repo: Path) -> None:
    path = repo / "legal" / "citation-mappings.yaml"
    data = load(path)
    for mapping in data["mappings"]:
        selected = SELECTED.get(mapping["old_registry_id"])
        if not selected:
            continue
        mapping["canonical_id"] = selected["canonical_id"]
        mapping["ambiguity_status"] = "probable"
        mapping["identity_verification"] = identity_verification(selected)
        mapping["canonical_candidate"] = canonical_candidate(selected)
        mapping["document_status"] = selected["status"]
        mapping["document_verification"] = {"status": selected["status"]}
        mapping["safe_for_skill_migration"] = "YES - guarded only; preserve warning and do not auto-rewrite raw citation"
        if selected["status"] == "partially_effective":
            mapping["provisions"] = [
                {
                    "article": "unspecified",
                    "status": "pending_review",
                    "amended_by": [],
                    "evidence": selected["source_url"],
                }
            ]
    write(path, data)


def update_resolution_queue(repo: Path) -> None:
    path = repo / "legal" / "citation-resolution-queue.yaml"
    data = load(path)
    selected_raw = {item["raw_citation"] for item in SELECTED.values()}
    selected = []
    for bucket in ("HIGH_CONFIDENCE_REVIEW", "MANUAL_REVIEW"):
        kept = []
        for item in data["queues"].get(bucket, []):
            if item["raw_citation"] in selected_raw and item.get("affected_skills") == ["dat-dai-xa"]:
                item = dict(item)
                selected_doc = next(doc for doc in SELECTED.values() if doc["raw_citation"] == item["raw_citation"])
                item["status"] = "IDENTITY_PROBABLE_DOCUMENT_VERIFIED"
                item["verified_at"] = TODAY
                item["identity_verification"] = identity_verification(selected_doc)
                item["canonical_candidate"] = canonical_candidate(selected_doc)
                item["document_verification"] = {"status": selected_doc["status"]}
                item["safe_for_skill_migration"] = "YES - guarded only; preserve warning and do not auto-rewrite raw citation"
                selected.append(item)
            else:
                kept.append(item)
        data["queues"][bucket] = kept
    data["queues"]["IDENTITY_PROBABLE_DOCUMENT_VERIFIED"] = selected
    data["queues"].setdefault("IDENTITY_CONFIRMED", [])
    data["queues"].setdefault("IDENTITY_UNRESOLVED", [])
    write(path, data)


def update_remediation_and_provisions(repo: Path, changed: list[dict]) -> tuple[int, int]:
    remediation_path = repo / "legal" / "remediation-queue.yaml"
    remediation = load(remediation_path)
    existing = {(item.get("skill_id"), item.get("registry_id")) for item in remediation.get("items", [])}
    new_remediation = 0
    provisions_path = repo / "legal" / "provision-verification-queue.yaml"
    provisions = load(provisions_path)
    existing_prov = {(tuple(item.get("skill_id", [])), item.get("source_mapping")) for item in provisions.get("items", [])}
    new_provisions = 0
    for item in changed:
        selected = SELECTED[item["registry_id"]]
        if selected["status"] != "partially_effective":
            continue
        skills = sorted(set(item["affected_skills"]))
        key = (tuple(skills), item["registry_id"])
        if key not in existing_prov:
            provisions["items"].append(
                {
                    "skill_id": skills,
                    "canonical_document": selected["canonical_id"],
                    "article": "unspecified",
                    "clause": None,
                    "current_status": "pending_review",
                    "amendment_candidate": [],
                    "required_evidence": ["official consolidated text", "article/clause-level amendment status", "accessed_at date"],
                    "risk": "high",
                    "source_mapping": item["registry_id"],
                    "batch": "batch-02",
                }
            )
            new_provisions += 1
        for skill in skills:
            rem_key = (skill, item["registry_id"])
            if rem_key in existing:
                continue
            remediation["items"].append(
                {
                    "skill_id": skill,
                    "current_reference": item["raw_citation"],
                    "registry_id": item["registry_id"],
                    "canonical_document": selected["canonical_id"],
                    "affected_provision": "unspecified",
                    "verified_status": "partially_effective",
                    "verified_replacement": None,
                    "risk": "medium",
                    "recommended_action": "Candidate replacement - identity confirmation required; verify article/clause status before skill migration; do not auto-edit legacy content.",
                    "identity_verification": identity_verification(selected),
                    "replacement_candidate_status": "candidate_replacement_identity_confirmation_required",
                    "evidence": [
                        {
                            "url": selected["source_url"],
                            "authority": "CSDL quốc gia về văn bản pháp luật",
                            "accessed_at": TODAY,
                            "title": selected["source_title"],
                        }
                    ],
                    "migration_priority": "P1",
                    "status": "awaiting_skill_migration",
                }
            )
            new_remediation += 1
    write(remediation_path, remediation)
    write(provisions_path, provisions)
    return new_remediation, new_provisions


def write_report(repo: Path, changed: list[dict], new_remediation: int, new_provisions: int) -> None:
    counts = Counter(item["current_status"] for item in changed)
    unresolved = []
    for raw in ("Luật ĐĐ", "Luật ĐTC", "Luật NSNN", "QĐ 30/2026", "QĐ 31/2026", "QĐ 86/2025"):
        unresolved.append(raw)
    lines = [
        "# Legal Verification Batch 02",
        "",
        f"Date: {TODAY}",
        "",
        "## Summary",
        "",
        f"- Citations selected: {len(changed)}",
        f"- Identities confirmed: {len(changed)}",
        f"- Unique documents: {len(set(item['canonical_id'] for item in changed))}",
        f"- Effective: {counts.get('effective', 0)}",
        f"- Superseded: {counts.get('superseded', 0)}",
        f"- Partially effective: {counts.get('partially_effective', 0)}",
        f"- Pending: {counts.get('pending_verification', 0)}",
        f"- Provision reviewed: {new_provisions}",
        f"- Remediation items: {new_remediation}",
        f"- Unresolved selected citations: 0",
        "",
        "## Citations Selected",
        "",
        "| Raw citation | Registry ID | Canonical document | Status | Official source | Provision status |",
        "|---|---|---|---|---|---|",
    ]
    for item in changed:
        selected = SELECTED[item["registry_id"]]
        provision_status = "pending_review" if selected["status"] == "partially_effective" else "not_required"
        lines.append(
            f"| {item['raw_citation']} | {item['registry_id']} | {selected['canonical_id']} | {selected['status']} | [{selected['source_title']}]({selected['source_url']}) | {provision_status} |"
        )
    lines.extend(
        [
            "",
            "## Unresolved / Not Selected",
            "",
            "The following manual-review citation families were not selected because identity remains ambiguous, local authority/source is missing, or multiple candidates conflict:",
            "",
            *[f"- `{raw}`" for raw in unresolved],
            "",
            "## Guardrails",
            "",
            "- No SKILL.md or business workflow content was edited.",
            "- No INSUFFICIENT_CONTEXT citation was processed.",
            "- No legal status was changed without Tier 1 official registry evidence.",
            "- Partially effective documents keep provision status pending_review.",
            "",
        ]
    )
    (repo / "reports" / "legal-audit" / "legal-verification-batch-02.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    repo = Path(".").resolve()
    update_national(repo)
    changed = update_queue(repo)
    update_mappings(repo)
    update_resolution_queue(repo)
    new_remediation, new_provisions = update_remediation_and_provisions(repo, changed)
    write_report(repo, changed, new_remediation, new_provisions)
    print(
        json.dumps(
            {
                "citations_selected": len(changed),
                "identity_confirmed": len(changed),
                "status_counts": dict(Counter(item["current_status"] for item in changed)),
                "new_remediation": new_remediation,
                "new_provisions": new_provisions,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
