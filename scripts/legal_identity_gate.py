#!/usr/bin/env python3
"""Separate raw citation identity confidence from document verification."""

from __future__ import annotations

import datetime as dt
import json
from collections import Counter
from pathlib import Path


BATCH_02 = {
    "NĐ 102": {
        "registry_id": "pending-nd-102-32bc022a20",
        "canonical_id": "canon-decree-102-2024-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "canonical_candidate": "102/2024/NĐ-CP",
        "document_status": "partially_effective",
        "skill": "dat-dai-xa",
        "confidence": 0.85,
        "evidence": [
            "raw citation omits year",
            "same skill contains 102/2024/NĐ-CP in legal reference tables and provision-level context",
            "skill domain is land administration",
            "official registry verifies candidate document status, not the raw citation identity by itself",
        ],
        "context_source": "skills/unclassified/dat-dai-xa plus legal/context-enriched-citations.yaml",
        "safe_for_skill_migration": "YES - guarded only; preserve warning and do not auto-rewrite raw citation",
    },
    "NĐ 226": {
        "registry_id": "pending-nd-226-45ed1115ad",
        "canonical_id": "canon-decree-226-2025-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "canonical_candidate": "226/2025/NĐ-CP",
        "document_status": "effective",
        "skill": "dat-dai-xa",
        "confidence": 0.85,
        "evidence": [
            "raw citation omits year",
            "same skill contains 226/2025/NĐ-CP in legal reference tables and land valuation context",
            "skill domain is land administration",
            "official registry verifies candidate document status, not the raw citation identity by itself",
        ],
        "context_source": "skills/unclassified/dat-dai-xa plus legal/context-enriched-citations.yaml",
        "safe_for_skill_migration": "YES - guarded only; preserve warning and do not auto-rewrite raw citation",
    },
    "NĐ 101": {
        "registry_id": "pending-nd-101-7fdaaded37",
        "canonical_id": "canon-decree-101-2024-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "canonical_candidate": "101/2024/NĐ-CP",
        "document_status": "partially_effective",
        "skill": "dat-dai-xa",
        "confidence": 0.85,
        "evidence": [
            "raw citation omits year",
            "same skill contains 101/2024/NĐ-CP in registration and certificate context",
            "skill domain is land administration",
            "official registry verifies candidate document status, not the raw citation identity by itself",
        ],
        "context_source": "skills/unclassified/dat-dai-xa plus legal/context-enriched-citations.yaml",
        "safe_for_skill_migration": "YES - guarded only; preserve warning and do not auto-rewrite raw citation",
    },
    "NĐ 151": {
        "registry_id": "pending-nd-151-1760595c17",
        "canonical_id": "canon-decree-151-2025-n-cp-csdl-quoc-gia-ve-van-ban-phap-luat",
        "canonical_candidate": "151/2025/NĐ-CP",
        "document_status": "partially_effective",
        "skill": "dat-dai-xa",
        "confidence": 0.85,
        "evidence": [
            "raw citation omits year",
            "same skill contains 151/2025/NĐ-CP in two-level authority and land delegation context",
            "skill domain is land administration",
            "official registry verifies candidate document status, not the raw citation identity by itself",
        ],
        "context_source": "skills/unclassified/dat-dai-xa plus legal/context-enriched-citations.yaml",
        "safe_for_skill_migration": "YES - guarded only; preserve warning and do not auto-rewrite raw citation",
    },
}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def identity_payload(raw: str) -> dict:
    spec = BATCH_02[raw]
    return {
        "status": "probable",
        "confidence": spec["confidence"],
        "evidence": spec["evidence"],
        "context_source": spec["context_source"],
    }


def document_payload(status: str, verification: dict | None) -> dict:
    return {
        "status": status,
        "source_url": (verification or {}).get("source_url"),
        "source_title": (verification or {}).get("source_title"),
        "source_authority": (verification or {}).get("source_authority"),
        "accessed_at": (verification or {}).get("accessed_at"),
        "verified_at": (verification or {}).get("verified_at"),
        "evidence_type": (verification or {}).get("evidence_type"),
        "effective_from": (verification or {}).get("effective_from"),
        "effective_to": (verification or {}).get("effective_to"),
        "superseded_by": (verification or {}).get("superseded_by", []),
        "notes": "Document status verified independently from abbreviated raw citation identity.",
    }


def update_national(repo: Path) -> None:
    path = repo / "legal" / "national.yaml"
    data = load(path)
    by_id = {spec["registry_id"]: raw for raw, spec in BATCH_02.items()}
    for doc in data.get("documents", []):
        raw = by_id.get(doc.get("id"))
        if not raw:
            continue
        spec = BATCH_02[raw]
        doc["identity_verification"] = identity_payload(raw)
        doc["canonical_candidate"] = {
            "canonical_id": spec["canonical_id"],
            "document_number": spec["canonical_candidate"],
        }
        doc["document_verification"] = document_payload(spec["document_status"], doc.get("verification"))
        verification = doc.get("verification")
        if isinstance(verification, dict):
            verification["notes"] = (
                "Batch 02 verified the official candidate document status. "
                f"Identity gate marks raw citation {raw} as probable because the raw text omits year."
            )
    write(path, data)


def update_verification_queue(repo: Path) -> None:
    path = repo / "legal" / "verification-queue.yaml"
    data = load(path)
    by_id = {spec["registry_id"]: raw for raw, spec in BATCH_02.items()}
    for item in data.get("items", []):
        raw = by_id.get(item.get("registry_id"))
        if not raw:
            continue
        spec = BATCH_02[raw]
        item["identity_verification"] = identity_payload(raw)
        item["canonical_candidate"] = {
            "canonical_id": spec["canonical_id"],
            "document_number": spec["canonical_candidate"],
        }
        item["document_verification"] = document_payload(spec["document_status"], item.get("verification"))
        item["replacement_candidate_status"] = "candidate_replacement_identity_confirmation_required"
        verification = item.get("verification")
        if isinstance(verification, dict):
            verification["notes"] = (
                "Document verification retained from Batch 02; raw citation identity is probable, not confirmed."
            )
    write(path, data)


def update_mappings(repo: Path) -> None:
    path = repo / "legal" / "citation-mappings.yaml"
    data = load(path)
    for mapping in data.get("mappings", []):
        raw = mapping.get("raw_citation")
        if raw not in BATCH_02:
            continue
        spec = BATCH_02[raw]
        mapping["ambiguity_status"] = "probable"
        mapping["identity_verification"] = identity_payload(raw)
        mapping["canonical_candidate"] = {
            "canonical_id": spec["canonical_id"],
            "document_number": spec["canonical_candidate"],
        }
        mapping["document_verification"] = {"status": spec["document_status"]}
        mapping["safe_for_skill_migration"] = spec["safe_for_skill_migration"]
    write(path, data)


def update_resolution_queue(repo: Path) -> None:
    path = repo / "legal" / "citation-resolution-queue.yaml"
    data = load(path)
    queues = data.setdefault("queues", {})
    selected = queues.pop("BATCH_02_VERIFIED", [])
    if not selected:
        selected = [
            item
            for bucket in queues.values()
            if isinstance(bucket, list)
            for item in bucket
            if item.get("raw_citation") in BATCH_02
        ]
    for item in selected:
        raw = item.get("raw_citation")
        if raw not in BATCH_02:
            continue
        spec = BATCH_02[raw]
        item["status"] = "IDENTITY_PROBABLE_DOCUMENT_VERIFIED"
        item["identity_verification"] = identity_payload(raw)
        item["canonical_candidate"] = {
            "canonical_id": spec["canonical_id"],
            "document_number": spec["canonical_candidate"],
        }
        item["document_verification"] = {"status": spec["document_status"]}
        item["safe_for_skill_migration"] = spec["safe_for_skill_migration"]
    queues["IDENTITY_PROBABLE_DOCUMENT_VERIFIED"] = selected
    queues.setdefault("IDENTITY_CONFIRMED", [])
    queues.setdefault("IDENTITY_UNRESOLVED", [])
    write(path, data)


def update_remediation(repo: Path) -> None:
    path = repo / "legal" / "remediation-queue.yaml"
    data = load(path)
    by_id = {spec["registry_id"]: raw for raw, spec in BATCH_02.items()}
    for item in data.get("items", []):
        raw = by_id.get(item.get("registry_id"))
        if not raw:
            continue
        item["identity_verification"] = identity_payload(raw)
        item["replacement_candidate_status"] = "candidate_replacement_identity_confirmation_required"
        item["recommended_action"] = (
            "Candidate replacement - identity confirmation required; verify article/clause status before skill migration; "
            "do not auto-edit legacy content."
        )
    write(path, data)


def write_report(repo: Path) -> None:
    rows = []
    for raw, spec in BATCH_02.items():
        rows.append(
            {
                "raw": raw,
                "skill": spec["skill"],
                "identity_status": "probable",
                "canonical_candidate": spec["canonical_candidate"],
                "document_status": spec["document_status"],
                "safe": spec["safe_for_skill_migration"],
            }
        )
    counts = Counter(row["identity_status"] for row in rows)
    status_counts = Counter(row["document_status"] for row in rows)
    lines = [
        "# Legal Identity Integrity Gate",
        "",
        f"- Generated at: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        "- Scope: Batch 2 citations only",
        "- Rule: document verification does not imply raw citation identity confirmation",
        "- Skill files changed: no",
        "",
        "## Summary",
        f"- Citations reviewed: {len(rows)}",
        f"- Identity confirmed: {counts.get('confirmed', 0)}",
        f"- Identity probable: {counts.get('probable', 0)}",
        f"- Identity ambiguous: {counts.get('ambiguous', 0)}",
        f"- Identity unresolved: {counts.get('unresolved', 0)}",
        f"- Effective documents: {status_counts.get('effective', 0)}",
        f"- Partially effective documents: {status_counts.get('partially_effective', 0)}",
        "- Safe for direct citation replacement: 0",
        "- Safe for guarded migration without automatic citation rewrite: 4",
        "",
        "## Gate Table",
        "| Raw citation | Skill | Identity status | Canonical candidate | Document status | Safe for skill migration |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['raw']} | {row['skill']} | {row['identity_status']} | {row['canonical_candidate']} | {row['document_status']} | {row['safe']} |"
        )
    lines.extend(
        [
            "",
            "## Integrity Notes",
            "- All four raw citations omit the year.",
            "- Skill context contains land-domain references and fuller citation forms, making the candidate identity probable.",
            "- Because identity is probable rather than confirmed, remediation is protected as candidate replacement requiring identity confirmation.",
            "- Existing Tier 1 document status provenance is retained in registry and verification queue records.",
            "",
            "## Blocker",
            "Direct P0 skill migration must not rewrite these raw citations to canonical document numbers until identity is confirmed, or the migration must preserve an explicit warning.",
            "",
        ]
    )
    out = repo / "reports" / "legal-audit" / "legal-identity-integrity-gate.md"
    out.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    repo = Path(__file__).resolve().parents[1]
    update_national(repo)
    update_verification_queue(repo)
    update_mappings(repo)
    update_resolution_queue(repo)
    update_remediation(repo)
    write_report(repo)
    print(json.dumps({"identity_probable": len(BATCH_02), "identity_confirmed": 0}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
