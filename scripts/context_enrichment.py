#!/usr/bin/env python3
"""Enrich unresolved citation context without verifying legal status."""

from __future__ import annotations

import datetime as dt
import json
import re
from collections import Counter
from pathlib import Path

from citation_resolver import enrich_parsed_from_context, parse_citation, queue_bucket, rank_candidates


PRIORITY_TERMS = (
    "dat-dai",
    "qsd-dat",
    "phan-cap",
    "ngan-sach",
    "dau-tu-cong",
    "can-bo-cong-chuc",
    "khoang-san",
)


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def skill_path(repo: Path, skill_id: str) -> Path | None:
    for base in (repo / "skills" / "unclassified", repo / "skills" / "common"):
        path = base / skill_id
        if path.exists():
            return path
    return None


def source_files_for(skill_dir: Path, raw_citation: str) -> list[str]:
    refs = load(skill_dir / "references.yaml").get("references", []) if (skill_dir / "references.yaml").exists() else []
    files = []
    for ref in refs:
        if ref.get("raw_citation") == raw_citation:
            files.extend(ref.get("source_files", []))
    return sorted(set(files or ["SKILL.md"]))


def find_excerpt(path: Path, raw: str) -> tuple[str, str]:
    if not path.exists():
        return "", "missing_source"
    text = path.read_text(encoding="utf-8")
    index = text.lower().find(raw.lower())
    if index < 0:
        number_match = re.search(r"\d+", raw)
        if number_match:
            index = text.find(number_match.group(0))
    if index < 0:
        return text[:500].replace("\n", " "), "file_start"
    start = max(0, index - 260)
    end = min(len(text), index + len(raw) + 260)
    line = text[:index].count("\n") + 1
    return text[start:end].replace("\n", " "), f"line:{line}"


def enriched_confidence(parsed, extracted: dict, candidates: list[dict]) -> dict:
    score = 0.0
    reasons = []
    if extracted.get("document_type"):
        score += 0.2
        reasons.append("document type extracted")
    if extracted.get("number"):
        score += 0.2
        reasons.append("number extracted")
    if extracted.get("year"):
        score += 0.25
        reasons.append("year available from citation/context")
    if extracted.get("authority"):
        score += 0.15
        reasons.append("authority available from citation/context")
    if extracted.get("article") or extracted.get("clause"):
        score += 0.1
        reasons.append("article or clause extracted")
    if candidates:
        score += min(0.1, candidates[0]["confidence"]["score"] / 10)
        reasons.append("candidate ranked but not verified")
    level = "high" if score >= 0.8 else "medium" if score >= 0.5 else "low"
    return {"score": round(min(score, 0.94), 2), "level": level, "reasons": reasons or list(parsed.reasons)}


def resolution_status(parsed, extracted: dict) -> str:
    if not extracted.get("document_type") or not extracted.get("number"):
        return "manual_review"
    if not extracted.get("year"):
        return "insufficient_context"
    if extracted.get("document_type") in {"decision", "resolution", "official_letter"} and not extracted.get("authority"):
        return "insufficient_context"
    return "context_enriched"


def make_context_items(repo: Path, insufficient: list[dict], canonical_docs: list[dict]) -> list[dict]:
    items = []
    for queue_item in insufficient:
        raw = queue_item["raw_citation"]
        for skill_id in queue_item.get("affected_skills", []):
            sdir = skill_path(repo, skill_id)
            if not sdir:
                continue
            files = source_files_for(sdir, raw)
            excerpts = []
            locations = []
            for rel in files:
                excerpt, location = find_excerpt(sdir / rel, raw)
                excerpts.append(excerpt)
                locations.append(f"{rel}:{location}")
            context = " ... ".join(part for part in excerpts if part)
            parsed = parse_citation(raw)
            extracted = enrich_parsed_from_context(parsed, context)
            synthetic_raw = raw
            if extracted.get("year") and parsed.year is None and parsed.number:
                synthetic_raw = f"{raw}/{extracted['year']}"
            enriched_parsed = parse_citation(synthetic_raw)
            candidates, _ = rank_candidates(enriched_parsed, canonical_docs, [skill_id])
            status = resolution_status(enriched_parsed, extracted)
            conf = enriched_confidence(enriched_parsed, extracted, candidates)
            if status == "context_enriched" and candidates and conf["score"] >= 0.8:
                queue_status = "HIGH_CONFIDENCE_REVIEW"
            elif status == "context_enriched":
                queue_status = "MANUAL_REVIEW"
            elif status == "manual_review":
                queue_status = "MANUAL_REVIEW"
            else:
                queue_status = "INSUFFICIENT_CONTEXT"
            items.append(
                {
                    "raw_citation": raw,
                    "affected_skill": skill_id,
                    "source_file": files,
                    "source_location": locations,
                    "context_excerpt": context[:1200],
                    "extracted": {k: v for k, v in extracted.items() if k != "reasons"},
                    "resolution_status": queue_status,
                    "confidence": conf,
                    "candidate_documents": candidates[:5],
                    "unresolved_reason": extracted.get("reasons", []),
                }
            )
    return items


def update_resolution_queue(repo: Path, enriched: list[dict]) -> dict:
    current = load(repo / "legal" / "citation-resolution-queue.yaml")
    queues = {key: list(value) for key, value in current.get("queues", {}).items()}
    insufficient = queues.get("INSUFFICIENT_CONTEXT", [])
    by_raw = {}
    for item in enriched:
        by_raw.setdefault(item["raw_citation"], []).append(item)
    rebuilt_insufficient = []
    for item in insufficient:
        statuses = {entry["resolution_status"] for entry in by_raw.get(item["raw_citation"], [])}
        if statuses and "INSUFFICIENT_CONTEXT" not in statuses:
            target = "HIGH_CONFIDENCE_REVIEW" if "HIGH_CONFIDENCE_REVIEW" in statuses else "MANUAL_REVIEW"
            moved = dict(item)
            moved["context_enrichment_status"] = "context_added_no_status_verification"
            moved["status"] = target
            queues[target].append(moved)
        else:
            kept = dict(item)
            kept["context_enrichment_status"] = "attempted_still_insufficient"
            rebuilt_insufficient.append(kept)
    queues["INSUFFICIENT_CONTEXT"] = rebuilt_insufficient
    write(repo / "legal" / "citation-resolution-queue.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "queues": queues})
    return queues


def provision_batch(repo: Path) -> tuple[list[dict], list[str]]:
    provisions = load(repo / "legal" / "provision-verification-queue.yaml").get("items", [])
    canonical = {doc["canonical_id"]: doc for doc in load(repo / "legal" / "canonical-documents.yaml").get("canonical_documents", [])}
    def priority(item: dict) -> tuple[int, int]:
        skills = " ".join(item.get("skill_id", []))
        return (0 if any(term in skills for term in PRIORITY_TERMS) else 1, 0 if item.get("risk") == "high" else 1)
    selected = sorted(provisions, key=priority)[:10]
    reviewed = []
    lines = ["# Provision Review Batch A", "", f"Date: {dt.date.today().isoformat()}", "", "| # | Skill(s) | Canonical document | Document status | Article | Clause | Provision status | Evidence | Disposition |", "|---:|---|---|---|---|---|---|---|---|"]
    for idx, item in enumerate(selected, 1):
        doc = canonical.get(item.get("canonical_document"), {})
        evidence = (doc.get("sources") or [{}])[0]
        status = "pending_review"
        reviewed.append(
            {
                **item,
                "document_status": doc.get("status"),
                "provision_status": status,
                "reviewed_at": dt.date.today().isoformat(),
                "evidence": evidence,
                "disposition": "Document-level evidence exists, but article/clause status remains pending until official consolidated provision is checked.",
            }
        )
        lines.append(
            f"| {idx} | {', '.join(item.get('skill_id', []))} | {item.get('canonical_document')} | {doc.get('status')} | {item.get('article')} | {item.get('clause') or ''} | {status} | {evidence.get('url', 'pending')} | keep pending_review |"
        )
    path = repo / "reports" / "legal-audit" / "provision-review-batch-a.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return reviewed, lines


def write_report(repo: Path, before: int, queues: dict, enriched: list[dict], provision_reviewed: list[dict]) -> dict:
    counts = {key: len(value) for key, value in queues.items()}
    after = counts.get("INSUFFICIENT_CONTEXT", 0)
    resolved = before - after
    local_unresolved = sum(1 for item in enriched if item["extracted"].get("document_type") in {"decision", "resolution", "official_letter"} and item["resolution_status"] == "INSUFFICIENT_CONTEXT")
    upgraded = sum(1 for item in enriched if item["confidence"]["level"] in {"medium", "high"})
    lines = [
        "# Context Enrichment Report",
        "",
        f"Date: {dt.date.today().isoformat()}",
        "",
        f"- 87 insufficient trước: {before}",
        f"- Resolved identity / moved from insufficient: {resolved}",
        f"- High-confidence: {counts.get('HIGH_CONFIDENCE_REVIEW', 0)}",
        f"- Manual review: {counts.get('MANUAL_REVIEW', 0)}",
        f"- Insufficient còn lại: {after}",
        f"- Local-document unresolved: {local_unresolved}",
        f"- Confidence upgraded: {upgraded}",
        f"- Provision reviewed: {len(provision_reviewed)}",
        f"- Provision still pending: {22 - len(provision_reviewed)}",
        "",
        "## Notes",
        "",
        "- Context enrichment reads source excerpts only and does not verify legal status.",
        "- Local QĐ/NQ/CV remains insufficient unless year, authority, locality/scope, and traceable source context are present.",
        "- Provision Batch A keeps provision status pending_review when only document-level evidence exists.",
        "",
    ]
    (repo / "reports" / "legal-audit" / "context-enrichment-report.md").write_text("\n".join(lines), encoding="utf-8")
    return {"before": before, "after": after, "resolved": resolved, "high_confidence": counts.get("HIGH_CONFIDENCE_REVIEW", 0), "manual": counts.get("MANUAL_REVIEW", 0), "local_unresolved": local_unresolved}


def main() -> int:
    repo = Path(".").resolve()
    queues = load(repo / "legal" / "citation-resolution-queue.yaml")["queues"]
    insufficient = queues["INSUFFICIENT_CONTEXT"]
    canonical_docs = load(repo / "legal" / "canonical-documents.yaml")["canonical_documents"]
    enriched = make_context_items(repo, insufficient, canonical_docs)
    write(repo / "legal" / "context-enriched-citations.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "items": enriched})
    updated_queues = update_resolution_queue(repo, enriched)
    provision_reviewed, _ = provision_batch(repo)
    summary = write_report(repo, len(insufficient), updated_queues, enriched, provision_reviewed)
    print(json.dumps({**summary, "enrichment_attempts": len(enriched), "provision_reviewed": len(provision_reviewed)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
