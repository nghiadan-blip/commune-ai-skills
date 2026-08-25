#!/usr/bin/env python3
"""Generate normalized citation and resolution queues."""

from __future__ import annotations

import datetime as dt
import json
from collections import Counter
from pathlib import Path

from citation_resolver import parse_citation, queue_bucket, rank_candidates


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def required_context(parsed, bucket: str) -> list[str]:
    fields = []
    if not parsed.year:
        fields.append("document year")
    if parsed.document_type in {"decision", "resolution", "official_letter"} and not parsed.authority:
        fields.append("issuing authority")
    if parsed.malformed:
        fields.append("remove explanatory text from citation")
    if bucket in {"MANUAL_REVIEW", "INSUFFICIENT_CONTEXT"}:
        fields.extend(["official source URL", "field/domain context", "article or clause if cited"])
    return sorted(set(fields))


def old_candidate_removed(item: dict, parsed, new_candidates: list[dict], canonical_by_id: dict[str, dict]) -> int:
    new_ids = {candidate.get("canonical_id") for candidate in new_candidates}
    removed = 0
    for candidate in item.get("candidate_documents", []):
        canonical_id = candidate.get("canonical_id")
        doc = canonical_by_id.get(canonical_id)
        if not doc:
            removed += 1
            continue
        if parsed.document_type and doc.get("document_type") != parsed.document_type:
            removed += 1
            continue
        if canonical_id not in new_ids:
            removed += 1
    return removed


def normalize(repo: Path) -> dict:
    ambiguous = load(repo / "legal" / "ambiguous-citations.yaml").get("items", [])
    canonical_docs = load(repo / "legal" / "canonical-documents.yaml").get("canonical_documents", [])
    canonical_by_id = {doc["canonical_id"]: doc for doc in canonical_docs}
    old_candidate_total = sum(len(item.get("candidate_documents", [])) for item in ambiguous)
    normalized_items = []
    queue_groups = {key: [] for key in ("AUTO_NORMALIZED", "HIGH_CONFIDENCE_REVIEW", "MANUAL_REVIEW", "INSUFFICIENT_CONTEXT")}
    false_candidates_removed = 0
    for item in ambiguous:
        parsed = parse_citation(item["raw_citation"])
        candidates, _ = rank_candidates(parsed, canonical_docs, item.get("affected_skills", []))
        false_candidates_removed += old_candidate_removed(item, parsed, candidates, canonical_by_id)
        bucket = queue_bucket(parsed, candidates)
        normalized = {
            "raw_citation": item["raw_citation"],
            "normalized": parsed.as_dict(),
            "context": {
                "affected_skills": item.get("affected_skills", []),
                "field_hints": [],
                "note": "Context is used only to rank candidates; it does not verify legal status.",
            },
            "candidate_documents": candidates,
            "resolution_status": "candidate_ranked" if candidates else parsed.resolution_status,
            "confidence": candidates[0]["confidence"] if candidates else {"score": 0.0, "level": "low", "reasons": parsed.as_dict()["reasons"]},
            "affected_skills": item.get("affected_skills", []),
            "occurrence_count": item.get("occurrence_count", 0),
        }
        normalized_items.append(normalized)
        queue_groups[bucket].append(
            {
                "raw_citation": item["raw_citation"],
                "normalized": parsed.as_dict(),
                "candidate_documents": candidates,
                "required_context": required_context(parsed, bucket),
                "affected_skills": item.get("affected_skills", []),
                "occurrence_count": item.get("occurrence_count", 0),
                "confidence": normalized["confidence"],
                "status": bucket,
            }
        )
    return {
        "ambiguous_before": len(ambiguous),
        "old_candidate_total": old_candidate_total,
        "false_candidates_removed": false_candidates_removed,
        "normalized_items": normalized_items,
        "queue_groups": queue_groups,
    }


def write_provision_queue(repo: Path) -> list[dict]:
    mappings = load(repo / "legal" / "citation-mappings.yaml").get("mappings", [])
    items = []
    for mapping in mappings:
        for provision in mapping.get("provisions", []):
            if provision.get("status") not in {"unknown", "amended", "superseded"}:
                continue
            items.append(
                {
                    "skill_id": mapping.get("affected_skills", []),
                    "canonical_document": mapping.get("canonical_id"),
                    "article": provision.get("article") or "unspecified",
                    "clause": provision.get("clause"),
                    "current_status": provision.get("status"),
                    "amendment_candidate": provision.get("amended_by", []),
                    "required_evidence": [
                        "official consolidated text",
                        "amending document and article-level effect",
                        "accessed_at date",
                    ],
                    "risk": "high" if mapping.get("document_status") == "partially_effective" else "medium",
                    "source_mapping": mapping.get("old_registry_id"),
                }
            )
    write(repo / "legal" / "provision-verification-queue.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "items": items})
    return items


def write_outputs(repo: Path, result: dict, provision_items: list[dict]) -> None:
    now = dt.datetime.now().isoformat(timespec="seconds")
    write(repo / "legal" / "normalized-citations.yaml", {"generated_at": now, "items": result["normalized_items"]})
    write(repo / "legal" / "citation-resolution-queue.yaml", {"generated_at": now, "queues": result["queue_groups"]})
    queue_counts = {key: len(value) for key, value in result["queue_groups"].items()}
    exact_normalized = sum(1 for item in result["normalized_items"] if item["normalized"]["resolution_status"] == "normalized")
    high_confidence = queue_counts["HIGH_CONFIDENCE_REVIEW"]
    manual = queue_counts["MANUAL_REVIEW"]
    insufficient = queue_counts["INSUFFICIENT_CONTEXT"]
    ambiguous_after = manual + insufficient
    lines = [
        "# Citation Resolution Review",
        "",
        f"Date: {dt.date.today().isoformat()}",
        "",
        "## Summary",
        "",
        f"- Ambiguous before: {result['ambiguous_before']}",
        f"- Ambiguous after normalization: {ambiguous_after}",
        f"- False candidates removed: {result['false_candidates_removed']}",
        f"- Exact normalized: {exact_normalized}",
        f"- High-confidence candidates: {high_confidence}",
        f"- Manual review: {manual}",
        f"- Insufficient context: {insufficient}",
        f"- Provision-level queue count: {len(provision_items)}",
        "",
        "## Queue Counts",
        "",
        *[f"- {key}: {value}" for key, value in queue_counts.items()],
        "",
        "## Guardrails",
        "",
        "- Candidate matching filters by document type before number/year.",
        "- Context only ranks candidates and never verifies legal status.",
        "- Local QĐ/NQ/CV items without authority remain INSUFFICIENT_CONTEXT.",
        "- Provision-level review is separated from document-level citation resolution.",
        "",
    ]
    write_path = repo / "reports" / "legal-audit" / "citation-resolution-review.md"
    write_path.parent.mkdir(parents=True, exist_ok=True)
    write_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    repo = Path(".").resolve()
    result = normalize(repo)
    provision_items = write_provision_queue(repo)
    write_outputs(repo, result, provision_items)
    queue_counts = {key: len(value) for key, value in result["queue_groups"].items()}
    print(
        json.dumps(
            {
                "ambiguous_before": result["ambiguous_before"],
                "ambiguous_after": queue_counts["MANUAL_REVIEW"] + queue_counts["INSUFFICIENT_CONTEXT"],
                "false_candidates_removed": result["false_candidates_removed"],
                "exact_normalized": sum(1 for item in result["normalized_items"] if item["normalized"]["resolution_status"] == "normalized"),
                "high_confidence": queue_counts["HIGH_CONFIDENCE_REVIEW"],
                "manual_review": queue_counts["MANUAL_REVIEW"],
                "insufficient_context": queue_counts["INSUFFICIENT_CONTEXT"],
                "provision_queue": len(provision_items),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
