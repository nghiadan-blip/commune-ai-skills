#!/usr/bin/env python3
"""Assess which skills are affected by legal change candidates."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any

import commune_skills


AUTHORITY_TYPES = {"authority_changed", "procedure_changed"}
BREAKING_TYPES = {"fully_repealed", "expired"}
PROVISION_TYPES = {"amended", "supplemented", "partially_repealed", "provision_changed", "effective_date_changed"}


def load_jsonish(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else {}


def registry_documents(root: Path) -> dict[str, dict[str, Any]]:
    docs: dict[str, dict[str, Any]] = {}
    for doc in load_jsonish(root / "legal" / "canonical-documents.yaml").get("canonical_documents", []):
        if doc.get("canonical_id"):
            docs[doc["canonical_id"]] = doc
    for doc_id, doc in commune_skills.load_registry(root).items():
        docs.setdefault(doc_id, doc)
    return docs


def refs_by_skill(root: Path) -> dict[str, list[dict[str, Any]]]:
    refs: dict[str, list[dict[str, Any]]] = {}
    for row in commune_skills.inventory(root):
        refs[row["id"]] = load_jsonish(root / row["path"] / "references.yaml").get("references", [])
    return refs


def dependency_children(root: Path) -> dict[str, set[str]]:
    children: dict[str, set[str]] = {}
    for row in commune_skills.inventory(root):
        for dep in row.get("dependencies", []):
            children.setdefault(dep, set()).add(row["id"])
    return children


def impact_level(change: dict[str, Any], ref: dict[str, Any] | None = None) -> int:
    change_type = change.get("change_type") or "new_document"
    if change_type in BREAKING_TYPES:
        return 4
    if change_type in AUTHORITY_TYPES:
        return 3
    if change_type in PROVISION_TYPES:
        return 2
    if change.get("old_document") or change.get("new_document"):
        return 1
    if ref and ref.get("document_status") in {"superseded", "expired"}:
        return 2
    return 0


def relationship_candidates(root: Path, change: dict[str, Any]) -> set[str]:
    docs = registry_documents(root)
    candidates = {value for value in (change.get("old_document"), change.get("new_document")) if value}
    new_doc = docs.get(change.get("new_document") or "")
    if new_doc:
        for key in ("supersedes", "amends", "partially_repeals"):
            candidates.update(new_doc.get(key, []))
    old_doc = docs.get(change.get("old_document") or "")
    if old_doc:
        for key in ("superseded_by", "amended_by", "partially_repealed_by"):
            candidates.update(old_doc.get(key, []))
    return candidates


def skill_matches_change(skill_id: str, refs: list[dict[str, Any]], canonical_ids: set[str], change: dict[str, Any]) -> list[dict[str, Any]]:
    matches = []
    raw = {str(change.get("raw_citation") or ""), str(change.get("document_number") or "")}
    for ref in refs:
        ref_ids = {str(ref.get("canonical_id") or ""), str(ref.get("registry_id") or ""), str(ref.get("id") or "")}
        raw_refs = {str(ref.get("raw_citation") or "")}
        if ref_ids & canonical_ids or (raw - {""}) & raw_refs:
            matches.append(ref)
    return matches


def queue_related_skills(root: Path, canonical_ids: set[str]) -> set[str]:
    related: set[str] = set()
    for item in load_jsonish(root / "legal" / "remediation-queue.yaml").get("items", []):
        item_ids = {item.get("canonical_document"), item.get("registry_id"), item.get("old_reference"), item.get("candidate_new_reference")}
        if canonical_ids & {str(value) for value in item_ids if value}:
            if item.get("skill_id"):
                related.add(item["skill_id"])
    for item in load_jsonish(root / "legal" / "provision-verification-queue.yaml").get("items", []):
        item_ids = {item.get("canonical_document"), item.get("source_mapping")}
        if canonical_ids & {str(value) for value in item_ids if value}:
            related.update(item.get("skill_id", []))
    for mapping in load_jsonish(root / "legal" / "citation-mappings.yaml").get("mappings", []):
        item_ids = {mapping.get("canonical_id"), mapping.get("old_registry_id")}
        if canonical_ids & {str(value) for value in item_ids if value}:
            related.update(mapping.get("affected_skills", []))
    return related


def analyze_change(root: Path, change: dict[str, Any]) -> dict[str, Any]:
    canonical_ids = relationship_candidates(root, change)
    if change.get("canonical_document"):
        canonical_ids.add(change["canonical_document"])
    refs = refs_by_skill(root)
    children = dependency_children(root)
    affected: dict[str, dict[str, Any]] = {}

    for skill_id, skill_refs in refs.items():
        matches = skill_matches_change(skill_id, skill_refs, canonical_ids, change)
        if matches:
            ref = matches[0]
            level = impact_level(change, ref)
            affected[skill_id] = {
                "skill_id": skill_id,
                "current_reference": ref.get("raw_citation") or ref.get("registry_id") or ref.get("canonical_id"),
                "canonical_document": ref.get("canonical_id") or ref.get("registry_id") or change.get("old_document"),
                "affected_provision": ", ".join(change.get("affected_provisions", [])) or ref.get("affected_provision") or "unspecified",
                "impact_level": level,
                "authority_impact": level >= 3 or change.get("change_type") == "authority_changed",
                "workflow_impact": level >= 3 or change.get("change_type") == "procedure_changed",
                "localization_impact": bool(ref.get("locality") or change.get("locality")),
                "recommendation": recommendation_for_level(level),
            }

    for skill_id in queue_related_skills(root, canonical_ids):
        level = impact_level(change)
        affected.setdefault(
            skill_id,
            {
                "skill_id": skill_id,
                "current_reference": change.get("old_document"),
                "canonical_document": change.get("old_document") or change.get("new_document"),
                "affected_provision": ", ".join(change.get("affected_provisions", [])) or "unspecified",
                "impact_level": level,
                "authority_impact": level >= 3,
                "workflow_impact": level >= 3,
                "localization_impact": False,
                "recommendation": recommendation_for_level(level),
            },
        )

    for skill_id in list(affected):
        for child in children.get(skill_id, set()):
            level = max(1, affected[skill_id]["impact_level"])
            affected.setdefault(
                child,
                {
                    "skill_id": child,
                    "current_reference": f"dependency:{skill_id}",
                    "canonical_document": affected[skill_id]["canonical_document"],
                    "affected_provision": affected[skill_id]["affected_provision"],
                    "impact_level": level,
                    "authority_impact": affected[skill_id]["authority_impact"],
                    "workflow_impact": affected[skill_id]["workflow_impact"],
                    "localization_impact": affected[skill_id]["localization_impact"],
                    "recommendation": "Review dependency impact before release.",
                },
            )

    levels = Counter(item["impact_level"] for item in affected.values())
    return {"affected_skills": sorted(affected.values(), key=lambda item: item["skill_id"]), "impact_level_counts": dict(levels)}


def recommendation_for_level(level: int) -> str:
    return {
        0: "Record informational change; no skill logic update proposed.",
        1: "Review references.yaml, provenance, changelog, and tests.",
        2: "Keep skill guarded until provision-level review is complete.",
        3: "Human review required for SKILL.md workflow, authority tests, references, and changelog.",
        4: "Prepare blocked recommendation; do not auto-change runtime_status in this milestone.",
    }[level]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=".")
    parser.add_argument("--change-file")
    parser.add_argument("--document")
    args = parser.parse_args(argv)
    root = Path(args.repo).resolve()
    if args.change_file:
        change = load_jsonish(Path(args.change_file))
    else:
        change = {"old_document": args.document, "change_type": "new_document"}
    print(json.dumps(analyze_change(root, change), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
