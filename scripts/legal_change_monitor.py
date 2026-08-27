#!/usr/bin/env python3
"""Legal change discovery, queueing, and reporting CLI."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from legal_sources.base import (  # noqa: E402
    CHANGE_TYPES,
    assert_tier_allows_verification,
    change_id_for,
    load_jsonish,
    normalize_candidate,
    transition_allowed,
    write_jsonish,
)
from legal_sources.manual import ManualSourceAdapter  # noqa: E402
from legal_sources.official_web import OfficialWebSourceAdapter  # noqa: E402
from legal_sources.uploaded_file import UploadedFileSourceAdapter  # noqa: E402
import legal_impact_analyzer  # noqa: E402


ADAPTERS = {
    "manual_url": ManualSourceAdapter,
    "uploaded_file": UploadedFileSourceAdapter,
    "official_web": OfficialWebSourceAdapter,
    "api": OfficialWebSourceAdapter,
    "rss": OfficialWebSourceAdapter,
}


def now_local() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def load_sources(root: Path) -> list[dict[str, Any]]:
    sources = load_jsonish(root / "legal" / "sources.yaml").get("sources", [])
    required = {
        "source_id",
        "name",
        "type",
        "authority",
        "jurisdiction",
        "source_tier",
        "priority",
        "enabled",
        "update_frequency",
        "verification_required",
    }
    for source in sources:
        missing = required - set(source)
        if missing:
            raise ValueError(f"Source {source.get('source_id') or 'UNKNOWN'} missing fields: {', '.join(sorted(missing))}")
        if source["type"] not in ADAPTERS:
            raise ValueError(f"Unsupported source type: {source['type']}")
        if source["jurisdiction"] not in {"country", "province", "commune"}:
            raise ValueError(f"Unsupported source jurisdiction: {source['jurisdiction']}")
    return sorted(sources, key=lambda item: (item.get("priority", 100), item["source_id"]))


def source_by_id(root: Path, source_id: str | None) -> dict[str, Any]:
    sources = load_sources(root)
    if source_id:
        for source in sources:
            if source["source_id"] == source_id:
                return source
        raise ValueError(f"Unknown source_id: {source_id}")
    for source in sources:
        if source.get("enabled") and source["type"] == "manual_url":
            return source
    raise ValueError("No enabled manual source configured.")


def adapter_for(source: dict[str, Any]):
    return ADAPTERS[source["type"]](source)


def discover(root: Path, *, source_id: str | None = None, payload: str | None = None, ingest: str | None = None) -> list[dict[str, Any]]:
    candidates: list[dict[str, Any]] = []
    if ingest:
        source_type = "uploaded_file" if Path(ingest).exists() else "manual_url"
        source = next((item for item in load_sources(root) if item["type"] == source_type and item.get("enabled")), None)
        if not source:
            raise ValueError(f"No enabled source for ingest type: {source_type}")
        candidates.extend(adapter_for(source).candidates(ingest))
    elif payload and not source_id and payload.startswith("canon-"):
        candidates.append(
            normalize_candidate(
                {
                    "title": payload,
                    "old_document": payload,
                    "source_id": "manual-operator",
                    "source_tier": 2,
                    "jurisdiction": "country",
                    "change_type": "new_document",
                    "verification_status": "pending_verification",
                    "identity_status": "unresolved",
                    "raw_metadata": {"document_scan": payload},
                }
            )
        )
    elif payload or source_id:
        source = source_by_id(root, source_id)
        candidates.extend(adapter_for(source).candidates(payload))
    else:
        for source in load_sources(root):
            if source.get("enabled") and source["type"] in {"official_web", "api", "rss"}:
                candidates.extend(adapter_for(source).candidates(None))
    normalized = []
    for candidate in candidates:
        normalized_candidate = normalize_candidate(candidate)
        assert_tier_allows_verification(normalized_candidate)
        normalized.append(normalized_candidate)
    return normalized


def build_change(candidate: dict[str, Any], impact: dict[str, Any]) -> dict[str, Any]:
    level_counts = impact.get("impact_level_counts", {})
    max_level = max([int(level) for level in level_counts] or [0])
    evidence = [
        {
            "source_id": candidate.get("source_id"),
            "source_tier": candidate.get("source_tier"),
            "source_url": candidate.get("source_url"),
            "verification_required": True,
        }
    ]
    change = {
        "change_id": change_id_for(candidate, candidate.get("change_type"), candidate.get("old_document")),
        "detected_at": candidate.get("detected_at"),
        "source_id": candidate.get("source_id"),
        "source_tier": candidate.get("source_tier"),
        "old_document": candidate.get("old_document"),
        "new_document": candidate.get("canonical_document") or candidate.get("document_number"),
        "change_type": candidate.get("change_type"),
        "verification_status": candidate.get("verification_status", "pending_verification"),
        "identity_status": candidate.get("identity_status", "unresolved"),
        "affected_provisions": candidate.get("affected_provisions", []),
        "potential_skills": [item["skill_id"] for item in impact.get("affected_skills", [])],
        "impact_level": max_level,
        "review_status": "pending_human_review",
        "evidence": evidence,
        "recommended_action": recommendation_for_change(max_level),
        "suggested_change": {
            "old_reference": candidate.get("old_document"),
            "proposed_reference": candidate.get("document_number") or candidate.get("canonical_document"),
            "identity_status": candidate.get("identity_status", "unresolved"),
            "confidence": candidate.get("confidence", "candidate"),
            "evidence": evidence,
            "safe_for_auto_apply": False,
        },
    }
    if max_level >= 3 or change["verification_status"] in {"HIGH", "CRITICAL"}:
        change["alert"] = {
            "severity": "CRITICAL" if max_level >= 4 else "HIGH",
            "change_id": change["change_id"],
            "affected_skills": change["potential_skills"],
            "action_required": "Human legal and workflow review required.",
            "review_deadline": "PENDING_ASSIGNMENT",
        }
        change["github_issue_payload"] = {
            "title": f"[LEGAL CHANGE] {change['new_document'] or change['change_id']} affects {len(change['potential_skills'])} skills",
            "labels": ["legal-change", "needs-review", "high-risk"],
            "body": "Prepared payload only; connector creation is outside this milestone.",
        }
    return change


def recommendation_for_change(level: int) -> str:
    if level >= 4:
        return "Prepare blocked recommendation; do not auto-edit runtime skill."
    if level == 3:
        return "Human review required for authority/procedure impact."
    if level == 2:
        return "Provision-level legal review required before relying on the skill."
    if level == 1:
        return "Reference update review required."
    return "Informational candidate; verify before any update."


def merge_changes(existing: list[dict[str, Any]], additions: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    by_id = {item["change_id"]: item for item in existing if item.get("change_id")}
    added = 0
    for item in additions:
        if item["change_id"] not in by_id:
            by_id[item["change_id"]] = item
            added += 1
    return sorted(by_id.values(), key=lambda item: item["change_id"]), added


def remediation_item(change: dict[str, Any], affected: dict[str, Any]) -> dict[str, Any]:
    return {
        "skill_id": affected["skill_id"],
        "old_reference": affected.get("current_reference") or change.get("old_document"),
        "candidate_new_reference": change.get("new_document"),
        "identity_status": change.get("identity_status"),
        "document_status": change.get("verification_status"),
        "affected_provision": affected.get("affected_provision"),
        "impact_level": affected.get("impact_level"),
        "authority_impact": affected.get("authority_impact"),
        "workflow_impact": affected.get("workflow_impact"),
        "localization_impact": affected.get("localization_impact"),
        "required_action": affected.get("recommendation"),
        "evidence": change.get("evidence", []),
        "status": "pending_human_review",
        "source_change_id": change.get("change_id"),
    }


def remediation_key(item: dict[str, Any]) -> tuple[str, str, str, str]:
    return (
        str(item.get("skill_id")),
        str(item.get("old_reference")),
        str(item.get("candidate_new_reference")),
        str(item.get("affected_provision")),
    )


def merge_remediation(existing: list[dict[str, Any]], additions: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    by_key = {remediation_key(item): item for item in existing}
    added = 0
    for item in additions:
        key = remediation_key(item)
        if key not in by_key:
            by_key[key] = item
            added += 1
    return list(by_key.values()), added


def write_reports(root: Path, summary: dict[str, Any], *, dry_run: bool) -> None:
    report_root = root / "reports" / "legal-change"
    report_root.mkdir(parents=True, exist_ok=True)
    marker = "DRY-RUN artifact; no queues, registry, or runtime skills were modified." if dry_run else "Scan artifact; queues may be updated, runtime skills are not modified."
    candidates = summary["candidates"]
    changes = summary["changes"]
    affected = summary["affected_skills"]
    levels = summary["impact_level_counts"]
    lines = [
        "# Legal Change Dry Run" if dry_run else "# Legal Change Scan",
        "",
        marker,
        "",
        "## Summary",
        f"- Candidates detected: {len(candidates)}",
        f"- Pending verification: {sum(1 for item in changes if item.get('verification_status') == 'pending_verification')}",
        f"- Verified changes: {sum(1 for item in changes if item.get('verification_status') == 'verified')}",
        f"- Potential replacements: {sum(1 for item in changes if item.get('old_document') and item.get('new_document'))}",
        f"- Affected skills: {len(affected)}",
        f"- Authority-impacting changes: {sum(1 for item in changes if item.get('impact_level', 0) >= 3)}",
        f"- Unresolved identities: {sum(1 for item in changes if item.get('identity_status') in {'probable', 'ambiguous', 'unresolved'})}",
        f"- Local-source findings: {sum(1 for item in candidates if item.get('jurisdiction') in {'province', 'commune'})}",
        f"- Proposed remediation: {summary.get('remediation_added', 0)}",
        f"- Blocked recommendations: {sum(1 for item in changes if item.get('impact_level') == 4)}",
        "- No-auto-update confirmation: true",
        "",
        "## Impact Levels",
    ]
    for level in range(5):
        lines.append(f"- LEVEL {level}: {levels.get(level, 0)}")
    lines.extend(["", "## Changes", "| Change | Type | Verification | Identity | Impact | Skills |", "|---|---|---|---|---:|---|"])
    for change in changes:
        lines.append(
            f"| {change['change_id']} | {change.get('change_type')} | {change.get('verification_status')} | "
            f"{change.get('identity_status')} | {change.get('impact_level')} | {', '.join(change.get('potential_skills', [])) or 'none'} |"
        )
    (report_root / ("dry-run.md" if dry_run else "scan.md")).write_text("\n".join(lines) + "\n", encoding="utf-8")

    affected_lines = [
        "# Affected Skills",
        "",
        marker,
        "",
        "| Skill | Reference | Document | Provision | Level | Authority | Workflow | Localization | Recommendation |",
        "|---|---|---|---|---:|---|---|---|---|",
    ]
    for item in affected:
        affected_lines.append(
            f"| {item['skill_id']} | {item.get('current_reference')} | {item.get('canonical_document')} | "
            f"{item.get('affected_provision')} | {item.get('impact_level')} | {item.get('authority_impact')} | "
            f"{item.get('workflow_impact')} | {item.get('localization_impact')} | {item.get('recommendation')} |"
        )
    (report_root / "affected-skills.md").write_text("\n".join(affected_lines) + "\n", encoding="utf-8")

    summary_lines = [
        "# Legal Change Summary",
        "",
        marker,
        "",
        f"- Candidates detected: {len(candidates)}",
        f"- Changes queued or proposed: {len(changes)}",
        f"- Queue idempotency additions: {summary.get('changes_added', 0)}",
        f"- Remediation idempotency additions: {summary.get('remediation_added', 0)}",
        "- Runtime skill auto-edits: 0",
        "- Auto citation confirmation: 0",
    ]
    (report_root / "change-summary.md").write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def run(root: Path, args: argparse.Namespace) -> dict[str, Any]:
    candidates = discover(root, source_id=args.source, payload=args.document, ingest=args.ingest)
    changes = []
    affected_all: dict[str, dict[str, Any]] = {}
    levels = {level: 0 for level in range(5)}

    for candidate in candidates:
        impact = legal_impact_analyzer.analyze_change(root, candidate)
        for item in impact["affected_skills"]:
            affected_all[item["skill_id"]] = item
            levels[item["impact_level"]] = levels.get(item["impact_level"], 0) + 1
        changes.append(build_change(candidate, impact))

    existing_queue = load_jsonish(root / "legal" / "change-queue.yaml").get("changes", [])
    merged_changes, changes_added = merge_changes(existing_queue, changes)

    remediation_additions = []
    for change in changes:
        for affected in legal_impact_analyzer.analyze_change(root, change)["affected_skills"]:
            remediation_additions.append(remediation_item(change, affected))
    existing_remediation = load_jsonish(root / "legal" / "remediation-queue.yaml").get("items", [])
    merged_remediation, remediation_added = merge_remediation(existing_remediation, remediation_additions)

    summary = {
        "generated_at": now_local(),
        "mode": "dry-run" if args.dry_run else "scan",
        "candidates": candidates,
        "changes": changes,
        "affected_skills": sorted(affected_all.values(), key=lambda item: item["skill_id"]),
        "impact_level_counts": levels,
        "changes_added": changes_added,
        "remediation_added": remediation_added,
        "runtime_skill_auto_edits": 0,
        "auto_citation_confirmation": 0,
    }

    write_reports(root, summary, dry_run=args.dry_run)
    if args.scan:
        write_jsonish(root / "legal" / "change-queue.yaml", {"changes": merged_changes})
        write_jsonish(root / "legal" / "remediation-queue.yaml", {"items": merged_remediation})
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--source")
    parser.add_argument("--since")
    parser.add_argument("--document")
    parser.add_argument("--ingest")
    args = parser.parse_args(argv)
    if not args.dry_run and not args.scan:
        args.dry_run = True
    if args.document and args.document not in CHANGE_TYPES and not args.document.startswith("canon-"):
        # Treat --document as payload unless it is an explicit canonical id or change type.
        pass
    summary = run(Path(args.repo).resolve(), args)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
