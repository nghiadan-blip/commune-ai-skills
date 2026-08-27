#!/usr/bin/env python3
"""Repository inventory, validation, and legal audit utilities."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path


REQUIRED_MANIFEST_FIELDS = {
    "id",
    "name",
    "version",
    "status",
    "scope",
    "risk_level",
    "dependencies",
    "last_verified",
}

LEGAL_STATUSES = {
    "effective",
    "expired",
    "superseded",
    "partially_effective",
    "pending_verification",
    "unknown",
}

IDENTITY_STATUSES = {
    "confirmed",
    "probable",
    "ambiguous",
    "unresolved",
}

SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")
URL_PATTERN = re.compile(r"^https?://[^\s]+$")


def load_data(path: Path) -> dict:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return {}
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path}: only JSON-compatible YAML is supported: {exc}") from exc


def write_data(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def repo_root_from(value: str | None) -> Path:
    return Path(value or ".").resolve()


def skill_dirs(root: Path) -> list[Path]:
    skills_root = root / "skills"
    if not skills_root.exists():
        return []
    return sorted(path.parent for path in skills_root.glob("*/*/SKILL.md"))


def load_registry(root: Path) -> dict[str, dict]:
    docs: dict[str, dict] = {}
    legal_root = root / "legal"
    registry_files = [legal_root / "national.yaml"]
    registry_files.extend(sorted((legal_root / "provinces").glob("*.yaml")) if (legal_root / "provinces").exists() else [])
    registry_files.extend(sorted((legal_root / "local").glob("*.yaml")) if (legal_root / "local").exists() else [])
    for path in registry_files:
        data = load_data(path)
        for doc in data.get("documents", []):
            doc_id = doc.get("id")
            if doc_id:
                docs[doc_id] = {**doc, "_registry_path": str(path.relative_to(root))}
    return docs


def load_remediation_queue(root: Path) -> set[tuple[str, str]]:
    data = load_data(root / "legal" / "remediation-queue.yaml")
    items = data.get("items", [])
    return {
        (item.get("skill_id"), item.get("registry_id") or item.get("canonical_document"))
        for item in items
        if item.get("status") == "awaiting_skill_migration"
    }


def load_remediation_queue_items(root: Path) -> list[dict]:
    return load_data(root / "legal" / "remediation-queue.yaml").get("items", [])


def load_citation_mappings(root: Path) -> list[dict]:
    return load_data(root / "legal" / "citation-mappings.yaml").get("mappings", [])


def load_ambiguous_citations(root: Path) -> list[dict]:
    return load_data(root / "legal" / "ambiguous-citations.yaml").get("items", [])


def load_normalized_citations(root: Path) -> list[dict]:
    return load_data(root / "legal" / "normalized-citations.yaml").get("items", [])


def load_resolution_queues(root: Path) -> dict:
    return load_data(root / "legal" / "citation-resolution-queue.yaml").get("queues", {})


def load_provision_queue(root: Path) -> list[dict]:
    return load_data(root / "legal" / "provision-verification-queue.yaml").get("items", [])


def load_context_enriched_citations(root: Path) -> list[dict]:
    return load_data(root / "legal" / "context-enriched-citations.yaml").get("items", [])


def load_legal_change_queue(root: Path) -> list[dict]:
    return load_data(root / "legal" / "change-queue.yaml").get("changes", [])


def identity_status_for(item: dict) -> str | None:
    identity = item.get("identity_verification")
    if isinstance(identity, dict):
        return identity.get("status")
    ambiguity = item.get("ambiguity_status")
    if ambiguity == "resolved":
        return "confirmed"
    if ambiguity in {"probable", "ambiguous", "unresolved"}:
        return ambiguity
    return None


def document_status_for(item: dict) -> str | None:
    document = item.get("document_verification")
    if isinstance(document, dict):
        return document.get("status")
    return item.get("document_status") or item.get("current_status") or item.get("verified_status")


def inventory(root: Path) -> list[dict]:
    rows = []
    for path in skill_dirs(root):
        manifest_path = path / "manifest.yaml"
        references_path = path / "references.yaml"
        manifest = load_data(manifest_path)
        references = load_data(references_path)
        skill_id = manifest.get("id") or path.name
        rows.append(
            {
                "id": skill_id,
                "name": manifest.get("name"),
                "group": path.parent.name,
                "path": str(path.relative_to(root)).replace("\\", "/"),
                "version": manifest.get("version"),
                "status": manifest.get("status", "missing_manifest" if not manifest_path.exists() else "unknown"),
                "compliance_state": manifest.get("compliance_state", "compliant" if manifest_path.exists() and references_path.exists() else "needs_migration"),
                "review_state": manifest.get("review_state", "pending_review"),
                "risk_level": manifest.get("risk_level"),
                "dependencies": manifest.get("dependencies", []),
                "last_verified": manifest.get("last_verified"),
                "manifest_present": manifest_path.exists(),
                "references_present": references_path.exists(),
                "reference_count": len(references.get("references", [])),
                "runtime_status": manifest.get("runtime_status"),
                "migration_status": manifest.get("migration_status"),
                "legal_verification_status": manifest.get("legal_verification_status"),
                "localization_required": manifest.get("localization_required"),
            }
        )
    return rows


def validate_manifest(path: Path) -> list[dict]:
    findings = []
    manifest_path = path / "manifest.yaml"
    if not manifest_path.exists():
        return [{"severity": "HIGH", "type": "missing_manifest", "skill": path.name, "message": "manifest.yaml is missing"}]
    manifest = load_data(manifest_path)
    missing = sorted(REQUIRED_MANIFEST_FIELDS - set(manifest))
    if missing:
        findings.append(
            {
                "severity": "HIGH",
                "type": "manifest_missing_field",
                "skill": manifest.get("id", path.name),
                "message": "Missing manifest fields: " + ", ".join(missing),
            }
        )
    if not isinstance(manifest.get("dependencies", []), list):
        findings.append(
            {
                "severity": "HIGH",
                "type": "dependency_shape",
                "skill": manifest.get("id", path.name),
                "message": "dependencies must be a list",
            }
        )
    version = manifest.get("version")
    if version is not None and not SEMVER_PATTERN.match(str(version)):
        findings.append(
            {
                "severity": "HIGH",
                "type": "invalid_version",
                "skill": manifest.get("id", path.name),
                "message": "version must use MAJOR.MINOR.PATCH",
            }
        )
    return findings


def validate_dependencies(skills: list[dict]) -> list[dict]:
    findings = []
    known = {row["id"] for row in skills}
    for row in skills:
        for dep in row.get("dependencies", []):
            if dep not in known:
                findings.append(
                    {
                        "severity": "HIGH",
                        "type": "missing_dependency",
                        "skill": row["id"],
                        "message": f"Dependency not found: {dep}",
                    }
                )
    return findings


def validate_duplicate_ids(skills: list[dict]) -> list[dict]:
    findings = []
    by_id: dict[str, list[str]] = {}
    for row in skills:
        by_id.setdefault(row["id"], []).append(row["path"])
    for skill_id, paths in sorted(by_id.items()):
        if len(paths) > 1:
            findings.append(
                {
                    "severity": "MEDIUM",
                    "type": "duplicate_skill_id",
                    "skill": skill_id,
                    "message": "Duplicate skill ID appears at: " + ", ".join(paths),
                }
            )
    return findings


def validate_migrated_skill(path: Path) -> list[dict]:
    findings = []
    manifest = load_data(path / "manifest.yaml")
    migration_status = str(manifest.get("migration_status") or "")
    if not migration_status.startswith("migrated"):
        return findings
    skill_id = manifest.get("id", path.name)
    required = {
        "id",
        "name",
        "version",
        "domain",
        "risk_level",
        "runtime_status",
        "migration_status",
        "legal_verification_status",
        "localization_required",
        "dependencies",
        "last_reviewed",
    }
    missing = sorted(key for key in required if key not in manifest)
    if missing:
        findings.append(
            {
                "severity": "HIGH",
                "type": "migrated_manifest_missing_field",
                "skill": skill_id,
                "message": "Missing migrated manifest fields: " + ", ".join(missing),
            }
        )
    if manifest.get("runtime_status") not in {"production_ready", "guarded", "blocked"}:
        findings.append(
            {
                "severity": "HIGH",
                "type": "invalid_runtime_status",
                "skill": skill_id,
                "message": "runtime_status must be production_ready, guarded, or blocked.",
            }
        )
    if not isinstance(manifest.get("localization_required"), bool):
        findings.append(
            {
                "severity": "HIGH",
                "type": "missing_localization_flag",
                "skill": skill_id,
                "message": "Migrated skills must set localization_required to true or false.",
            }
        )
    authority = load_data(path / "tests" / "authority.yaml")
    if not authority.get("cases"):
        findings.append(
            {
                "severity": "HIGH",
                "type": "migrated_skill_missing_authority_test",
                "skill": skill_id,
                "message": "Migrated high-risk skill must include at least one authority test case.",
            }
        )
    references = load_data(path / "references.yaml").get("references", [])
    for ref in references:
        missing_ref = [
            key
            for key in ("raw_citation", "canonical_id", "identity_status", "document_status", "provision_status", "source", "migration_guard")
            if key not in ref
        ]
        if missing_ref:
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "migrated_reference_missing_provenance",
                    "skill": skill_id,
                    "message": "Reference missing provenance fields: " + ", ".join(missing_ref),
                }
            )
        if ref.get("identity_status") == "probable" and re.search(r"\d+/\d{4}/", str(ref.get("raw_citation") or "")):
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "probable_citation_auto_rewritten",
                    "skill": skill_id,
                    "message": "Probable raw citation appears to have been rewritten to a full citation.",
                }
            )
    if manifest.get("runtime_status") == "production_ready":
        blocker = any(
            ref.get("identity_status") in {"probable", "ambiguous", "unresolved"}
            or ref.get("document_status") in {"pending_verification", "unknown", "superseded", "partially_effective"}
            or ref.get("provision_status") in {"pending_review", "unknown", "amended", "superseded"}
            for ref in references
        )
        if blocker:
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "production_ready_with_high_legal_blocker",
                    "skill": skill_id,
                    "message": "runtime_status cannot be production_ready while legal or authority blockers remain.",
                }
            )
    return findings


def validate_legal_registry(root: Path) -> list[dict]:
    findings = []
    registry = load_registry(root)
    canonical_docs = load_data(root / "legal" / "canonical-documents.yaml").get("canonical_documents", [])
    by_key: dict[tuple[str, str], list[str]] = {}
    for doc in canonical_docs:
        key = (str(doc.get("document_number") or "").lower(), str(doc.get("issuing_authority") or "").lower())
        if key[0] and key[1]:
            by_key.setdefault(key, []).append(doc.get("canonical_id"))
    for key, ids in sorted(by_key.items()):
        if len(set(ids)) > 1:
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "duplicate_canonical_legal_document",
                    "legal_document": ", ".join(sorted(set(ids))),
                    "message": "Multiple canonical documents share document number and issuing authority.",
                }
            )
    required = {
        "status",
        "verified_at",
        "verified_by",
        "source_url",
        "source_title",
        "source_authority",
        "accessed_at",
        "evidence_type",
        "effective_from",
        "effective_to",
        "superseded_by",
        "supersedes",
        "notes",
    }
    for doc_id, doc in sorted(registry.items()):
        status = doc.get("status", "unknown")
        if status not in LEGAL_STATUSES:
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "invalid_legal_status",
                    "legal_document": doc_id,
                    "message": f"Invalid Legal Registry status: {status}",
                }
            )
        if status in {"pending_verification", "unknown"}:
            continue
        verification = doc.get("verification")
        if not isinstance(verification, dict):
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "verified_record_missing_provenance",
                    "legal_document": doc_id,
                    "message": "Verified legal record must include a verification object.",
                }
            )
            continue
        missing = sorted(key for key in required if key not in verification)
        if missing:
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "verified_record_missing_provenance",
                    "legal_document": doc_id,
                    "message": "Missing verification fields: " + ", ".join(missing),
                }
            )
        source_url = verification.get("source_url")
        if not source_url or not URL_PATTERN.match(str(source_url)):
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "invalid_source_url",
                    "legal_document": doc_id,
                    "message": "Verified legal record must include a valid source_url.",
                }
            )
        if not verification.get("accessed_at"):
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "verified_record_missing_accessed_at",
                    "legal_document": doc_id,
                    "message": "Verified legal record must include accessed_at.",
                }
            )
        if status == "superseded" and not (verification.get("superseded_by") or doc.get("superseded_by")):
            findings.append(
                {
                    "severity": "HIGH",
                    "type": "superseded_without_replacement_evidence",
                    "legal_document": doc_id,
                    "message": "Superseded records must identify verified replacement evidence.",
                }
            )
    return findings


def extract_inline_reference_ids(skill_md: Path) -> list[str]:
    if not skill_md.exists():
        return []
    text = skill_md.read_text(encoding="utf-8")
    return sorted(set(re.findall(r"LEGAL\(([A-Za-z0-9_.:-]+)\)", text)))


def legal_findings(root: Path, review_days: int = 180) -> dict:
    findings = []
    registry = load_registry(root)
    remediated = load_remediation_queue(root)
    skills = inventory(root)
    today = dt.date.today()
    references_scanned = 0
    status_counts = {status: 0 for status in sorted(LEGAL_STATUSES)}
    status_counts["missing_registry"] = 0
    affected_skills: set[str] = set()

    for row in skills:
        skill_path = root / row["path"]
        refs = load_data(skill_path / "references.yaml").get("references", [])
        inline_ids = [{"registry_id": ref_id, "source": "SKILL.md"} for ref_id in extract_inline_reference_ids(skill_path / "SKILL.md")]
        seen = set()
        merged_refs = []
        for ref in refs + inline_ids:
            ref_id = ref.get("registry_id") or ref.get("id")
            if ref_id and ref_id not in seen:
                seen.add(ref_id)
                merged_refs.append(ref)
        references_scanned += len(merged_refs)

        for ref in merged_refs:
            ref_id = ref.get("registry_id") or ref.get("id")
            doc = registry.get(ref_id)
            if not doc:
                status_counts["missing_registry"] += 1
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": row["id"],
                        "legal_document": ref_id or "UNKNOWN",
                        "status": "missing_registry",
                        "replacement": "NONE",
                        "action": "Add or verify the legal document in Legal Registry.",
                    }
                )
                continue
            status = doc.get("status", "unknown")
            if status not in status_counts:
                status_counts[status] = 0
            status_counts[status] += 1
            if status == "expired":
                severity = "HIGH" if (row["id"], ref_id) in remediated else "CRITICAL" if row.get("risk_level") == "high" else "HIGH"
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": severity,
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "NONE",
                        "action": "Legal review required before relying on this citation." if severity == "CRITICAL" else "Migration blocker tracked in remediation queue.",
                    }
                )
            elif status == "superseded":
                replacement = ", ".join(doc.get("superseded_by", [])) or "PENDING_VERIFICATION"
                severity = "HIGH" if (row["id"], ref_id) in remediated else "CRITICAL" if row.get("risk_level") == "high" else "HIGH"
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": severity,
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": replacement,
                        "action": "Review verified replacement chain; do not auto-edit citations." if severity == "CRITICAL" else "Verified replacement tracked in remediation queue; migrate citation before production use.",
                    }
                )
            elif status == "partially_effective":
                severity = "HIGH" if row.get("risk_level") == "high" else "MEDIUM"
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": severity,
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "PARTIAL_REVIEW_REQUIRED",
                        "action": "Check the cited article or clause before relying on this citation.",
                    }
                )
            elif status in {"pending_verification", "unknown"}:
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "NONE",
                        "action": "Verify legal status from an official source.",
                    }
                )
            elif status not in LEGAL_STATUSES:
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": "HIGH",
                        "skill": row["id"],
                        "legal_document": ref_id,
                        "status": status,
                        "replacement": "NONE",
                        "action": "Correct invalid Legal Registry status.",
                    }
                )

        last_verified = row.get("last_verified")
        if last_verified:
            try:
                verified_date = dt.date.fromisoformat(last_verified)
                if (today - verified_date).days > review_days:
                    affected_skills.add(row["id"])
                    findings.append(
                        {
                            "severity": "MEDIUM",
                            "skill": row["id"],
                            "legal_document": "skill:last_verified",
                            "status": "stale_review",
                            "replacement": "NONE",
                            "action": "Refresh legal review date after verification.",
                        }
                    )
            except ValueError:
                affected_skills.add(row["id"])
                findings.append(
                    {
                        "severity": "LOW",
                        "skill": row["id"],
                        "legal_document": "skill:last_verified",
                        "status": "invalid_date",
                        "replacement": "NONE",
                        "action": "Use YYYY-MM-DD for manifest last_verified.",
                    }
                )

    for mapping in load_citation_mappings(root):
        identity_status = identity_status_for(mapping)
        document_status = document_status_for(mapping)
        if identity_status and identity_status not in IDENTITY_STATUSES:
            for skill_id in mapping.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "HIGH",
                        "skill": skill_id,
                        "legal_document": mapping.get("canonical_id") or mapping.get("old_registry_id") or "UNKNOWN",
                        "status": "invalid_identity_status",
                        "replacement": "NONE",
                        "action": "Use a valid identity_verification status: confirmed, probable, ambiguous, or unresolved.",
                    }
                )
        if identity_status in {"probable", "ambiguous"} and document_status in LEGAL_STATUSES - {"pending_verification", "unknown"}:
            for skill_id in mapping.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "HIGH",
                        "skill": skill_id,
                        "legal_document": mapping.get("canonical_id") or mapping.get("old_registry_id") or "UNKNOWN",
                        "status": f"identity_{identity_status}_document_verified",
                        "replacement": "CANDIDATE_ONLY",
                        "action": "Keep raw citation identity separate from document status; do not mark probable or ambiguous identity as fully verified.",
                    }
                )
        if identity_status in {"ambiguous", "unresolved"}:
            for skill_id in mapping.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": skill_id,
                        "legal_document": mapping.get("canonical_id") or mapping.get("old_registry_id") or "UNKNOWN",
                        "status": "ambiguous_citation",
                        "replacement": "NONE",
                        "action": "Resolve ambiguous raw citation before legal verification.",
                    }
                )
        for provision in mapping.get("provisions", []):
            if provision.get("status") in {"amended", "superseded", "unknown"}:
                for skill_id in mapping.get("affected_skills", []):
                    severity = "HIGH" if provision.get("status") in {"amended", "superseded"} else "MEDIUM"
                    affected_skills.add(skill_id)
                    findings.append(
                        {
                            "severity": severity,
                            "skill": skill_id,
                            "legal_document": mapping.get("canonical_id") or mapping.get("old_registry_id") or "UNKNOWN",
                            "status": f"provision_{provision.get('status')}",
                            "replacement": ", ".join(provision.get("amended_by", [])) or "NONE",
                            "action": "Review article/clause-level legal effect before production use.",
                        }
                )

    for item in load_resolution_queues(root).get("IDENTITY_PROBABLE_DOCUMENT_VERIFIED", []):
        identity_status = identity_status_for(item)
        if identity_status != "probable":
            for skill_id in item.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "HIGH",
                        "skill": skill_id,
                        "legal_document": item.get("raw_citation", "UNKNOWN"),
                        "status": "identity_queue_semantics_mismatch",
                        "replacement": "NONE",
                        "action": "IDENTITY_PROBABLE_DOCUMENT_VERIFIED items must carry identity_verification.status=probable.",
                    }
                )

    for item in load_resolution_queues(root).get("BATCH_02_VERIFIED", []):
        for skill_id in item.get("affected_skills", []):
            affected_skills.add(skill_id)
            findings.append(
                {
                    "severity": "HIGH",
                    "skill": skill_id,
                    "legal_document": item.get("raw_citation", "UNKNOWN"),
                    "status": "ambiguous_verification_bucket",
                    "replacement": "NONE",
                    "action": "Replace BATCH_02_VERIFIED with explicit identity/document verification queues.",
                }
            )

    for item in load_remediation_queue_items(root):
        identity_status = identity_status_for(item)
        replacement_status = item.get("replacement_candidate_status")
        if identity_status in {"probable", "ambiguous", "unresolved"} and replacement_status != "candidate_replacement_identity_confirmation_required":
            skill_id = item.get("skill_id", "UNKNOWN")
            affected_skills.add(skill_id)
            findings.append(
                {
                    "severity": "HIGH",
                    "skill": skill_id,
                    "legal_document": item.get("canonical_document") or item.get("registry_id") or "UNKNOWN",
                    "status": "unsafe_remediation_candidate",
                    "replacement": item.get("canonical_document") or "CANDIDATE_ONLY",
                    "action": "Remediation for unconfirmed identity must say candidate replacement - identity confirmation required.",
                }
            )

    for item in load_ambiguous_citations(root):
        for skill_id in item.get("affected_skills", []):
            affected_skills.add(skill_id)
            findings.append(
                {
                    "severity": "MEDIUM",
                    "skill": skill_id,
                    "legal_document": item.get("raw_citation", "UNKNOWN"),
                    "status": "ambiguous_citation",
                    "replacement": "CANDIDATE_ONLY",
                    "action": "Resolve ambiguous citation with official source and local context.",
                }
            )

    for item in load_normalized_citations(root):
        normalized = item.get("normalized", {})
        if normalized.get("malformed"):
            for skill_id in item.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": skill_id,
                        "legal_document": item.get("raw_citation", "UNKNOWN"),
                        "status": "malformed_citation",
                        "replacement": "NONE",
                        "action": "Clean citation text before legal verification.",
                    }
                )
        raw_type = normalized.get("document_type")
        wrong_candidates = [candidate for candidate in item.get("candidate_documents", []) if raw_type and candidate.get("document_type") != raw_type]
        if wrong_candidates:
            for skill_id in item.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "HIGH",
                        "skill": skill_id,
                        "legal_document": item.get("raw_citation", "UNKNOWN"),
                        "status": "wrong_type_candidate",
                        "replacement": "NONE",
                        "action": "Remove candidate documents with mismatched document type.",
                    }
                )

    for item in load_resolution_queues(root).get("INSUFFICIENT_CONTEXT", []):
        if item.get("confidence", {}).get("level") == "low":
            for skill_id in item.get("affected_skills", []):
                affected_skills.add(skill_id)
                findings.append(
                    {
                        "severity": "MEDIUM",
                        "skill": skill_id,
                        "legal_document": item.get("raw_citation", "UNKNOWN"),
                        "status": "unresolved_high_risk_citation" if item.get("occurrence_count", 0) >= 5 else "unresolved_citation",
                        "replacement": "NONE",
                        "action": "Add year, authority, and official source before verification.",
                    }
                )

    for item in load_provision_queue(root):
        for skill_id in item.get("skill_id", []):
            affected_skills.add(skill_id)
            findings.append(
                {
                    "severity": "HIGH" if item.get("risk") == "high" else "MEDIUM",
                    "skill": skill_id,
                    "legal_document": item.get("canonical_document") or item.get("source_mapping") or "UNKNOWN",
                    "status": "provision_needing_review",
                    "replacement": ", ".join(item.get("amendment_candidate", [])) or "NONE",
                    "action": "Verify provision-level effect separately from document-level status.",
                }
            )

    for item in load_context_enriched_citations(root):
        extracted = item.get("extracted", {})
        if item.get("resolution_status") == "INSUFFICIENT_CONTEXT" and extracted.get("document_type") in {"decision", "resolution", "official_letter"}:
            skill_id = item.get("affected_skill", "UNKNOWN")
            affected_skills.add(skill_id)
            missing = []
            if not extracted.get("year"):
                missing.append("year")
            if not extracted.get("authority"):
                missing.append("authority")
            if not extracted.get("locality"):
                missing.append("locality")
            findings.append(
                {
                    "severity": "MEDIUM",
                    "skill": skill_id,
                    "legal_document": item.get("raw_citation", "UNKNOWN"),
                    "status": "local_decision_missing_context",
                    "replacement": "NONE",
                    "action": "Add local authority/year/locality context before verification: " + ", ".join(missing or ["official source"]),
                }
            )
    return {
        "findings": findings,
        "references_scanned": references_scanned,
        "status_counts": status_counts,
        "affected_skills": sorted(affected_skills),
    }


def validate(root: Path) -> int:
    skills = inventory(root)
    findings = []
    for path in skill_dirs(root):
        findings.extend(validate_manifest(path))
        findings.extend(validate_migrated_skill(path))
        if not (path / "references.yaml").exists():
            findings.append({"severity": "HIGH", "type": "missing_references", "skill": path.name, "message": "references.yaml is missing"})
        if not (path / "CHANGELOG.md").exists():
            findings.append({"severity": "MEDIUM", "type": "missing_changelog", "skill": path.name, "message": "CHANGELOG.md is missing"})
        for test_name in ("normal.yaml", "edge-cases.yaml", "authority.yaml"):
            if not (path / "tests" / test_name).exists():
                findings.append({"severity": "MEDIUM", "type": "missing_test", "skill": path.name, "message": f"tests/{test_name} is missing"})
    findings.extend(validate_dependencies(skills))
    findings.extend(validate_duplicate_ids(skills))
    findings.extend(validate_legal_registry(root))
    legal = legal_findings(root)["findings"]
    findings.extend({"type": "legal", "message": item["action"], **item} for item in legal)

    print(json.dumps({"skills": len(skills), "findings": findings}, ensure_ascii=False, indent=2))
    return 1 if any(item["severity"] in {"CRITICAL", "HIGH"} for item in findings) else 0


def write_skill_registry(root: Path) -> None:
    write_data(root / "skill-registry.yaml", {"generated_from": "repository_inventory", "skills": inventory(root)})


def legal_audit(root: Path, report_date: str | None = None, create_issue: bool = False) -> Path:
    report_day = report_date or dt.date.today().isoformat()
    skills = inventory(root)
    audit = legal_findings(root)
    findings = audit["findings"]
    references_scanned = audit["references_scanned"]
    status_counts = audit["status_counts"]
    affected_skills = audit["affected_skills"]
    legal_changes = load_legal_change_queue(root)
    counts = {key: 0 for key in ("CRITICAL", "HIGH", "MEDIUM", "LOW")}
    for item in findings:
        counts[item["severity"]] = counts.get(item["severity"], 0) + 1
    status = "FINDINGS" if findings else "PASS"
    audit_time = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    lines = [
        f"# Weekly Legal Audit - {report_day}",
        f"Status: {status}",
        f"Audit time: {audit_time}",
        "",
        "## Summary",
        f"- Skills scanned: {len(skills)}",
        f"- References scanned: {references_scanned}",
        f"- Effective: {status_counts.get('effective', 0)}",
        f"- Expired: {status_counts.get('expired', 0)}",
        f"- Superseded: {status_counts.get('superseded', 0)}",
        f"- Partially effective: {status_counts.get('partially_effective', 0)}",
        f"- Pending verification: {status_counts.get('pending_verification', 0)}",
        f"- Unknown: {status_counts.get('unknown', 0)}",
        f"- Missing registry: {status_counts.get('missing_registry', 0)}",
        f"- Critical: {counts['CRITICAL']}",
        f"- High: {counts['HIGH']}",
        f"- Medium: {counts['MEDIUM']}",
        f"- Low: {counts['LOW']}",
        f"- Affected skills: {len(affected_skills)}",
        "",
        "## New legal documents detected",
        legal_change_rows(legal_changes, {"new_document"}),
        "",
        "## Potential replacements",
        legal_change_rows([item for item in legal_changes if item.get("old_document") and item.get("new_document")]),
        "",
        "## Verified replacements",
        legal_change_rows([item for item in legal_changes if item.get("verification_status") == "verified"]),
        "",
        "## Superseded documents",
        legal_change_rows(legal_changes, {"superseded"}),
        "",
        "## Expired documents",
        legal_change_rows(legal_changes, {"expired"}),
        "",
        "## Changed provisions",
        legal_change_rows(legal_changes, {"amended", "supplemented", "partially_repealed", "fully_repealed", "provision_changed"}),
        "",
        "## Authority-impacting changes",
        legal_change_rows([item for item in legal_changes if item.get("impact_level", 0) >= 3 or item.get("change_type") in {"authority_changed", "procedure_changed"}]),
        "",
        "## Blocked recommendations",
        legal_change_rows([item for item in legal_changes if item.get("impact_level") == 4]),
        "",
        "## Pending verification",
        legal_change_rows([item for item in legal_changes if item.get("verification_status") == "pending_verification"]),
        "",
        "## Pending remediation",
        pending_remediation_rows(root),
        "",
        "## Affected Skills",
        ", ".join(affected_skills) if affected_skills else "None",
        "",
        "## Findings",
        "| Severity | Skill | Legal document | Status | Verified replacement | Action |",
        "|---|---|---|---|---|---|",
    ]
    if findings:
        for item in findings:
            lines.append(
                f"| {item['severity']} | {item['skill']} | {item['legal_document']} | {item['status']} | {item['replacement']} | {item['action']} |"
            )
    else:
        lines.append("| LOW | NONE | NONE | effective | NONE | No action required. |")
    lines.extend(["", "## Unverified / unresolved", "None" if not findings else "See findings above.", "", "## GitHub issue"])
    issue_state = "NONE"
    if create_issue and findings:
        issue_state = "PENDING_MANUAL_GITHUB_CLI_OR_API_INTEGRATION"
    lines.append(f"Created/updated: {issue_state}")
    lines.append("")
    out = root / "reports" / "legal-audit" / f"{report_day}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out)
    return out


def legal_change_rows(changes: list[dict], change_types: set[str] | None = None) -> str:
    rows = [item for item in changes if change_types is None or item.get("change_type") in change_types]
    if not rows:
        return "None"
    lines = ["| Change | Type | Old | New | Verification | Impact | Skills |", "|---|---|---|---|---|---:|---|"]
    for item in rows:
        lines.append(
            f"| {item.get('change_id')} | {item.get('change_type')} | {item.get('old_document') or 'NONE'} | "
            f"{item.get('new_document') or 'NONE'} | {item.get('verification_status')} | {item.get('impact_level', 0)} | "
            f"{', '.join(item.get('potential_skills', [])) or 'none'} |"
        )
    return "\n".join(lines)


def pending_remediation_rows(root: Path) -> str:
    items = [
        item
        for item in load_remediation_queue_items(root)
        if item.get("status") in {"awaiting_skill_migration", "pending_human_review", "under_review"}
    ]
    if not items:
        return "None"
    lines = ["| Skill | Old reference | Candidate | Status | Action |", "|---|---|---|---|---|"]
    for item in items:
        lines.append(
            f"| {item.get('skill_id')} | {item.get('old_reference') or item.get('current_reference') or item.get('registry_id') or 'UNKNOWN'} | "
            f"{item.get('candidate_new_reference') or item.get('canonical_document') or 'PENDING_VERIFICATION'} | "
            f"{item.get('status')} | {item.get('required_action') or item.get('recommended_action')} |"
        )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="commune-skills")
    parser.add_argument("--repo", default=".")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("inventory")
    sub.add_parser("write-registry")
    sub.add_parser("validate")
    audit = sub.add_parser("legal-audit")
    audit.add_argument("--date")
    audit.add_argument("--create-issue", action="store_true")
    args = parser.parse_args(argv)
    root = repo_root_from(args.repo)
    if args.command == "inventory":
        print(json.dumps({"skills": inventory(root)}, ensure_ascii=False, indent=2))
        return 0
    if args.command == "write-registry":
        write_skill_registry(root)
        return 0
    if args.command == "validate":
        return validate(root)
    if args.command == "legal-audit":
        legal_audit(root, args.date, args.create_issue)
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
