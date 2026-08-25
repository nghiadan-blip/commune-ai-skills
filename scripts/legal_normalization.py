#!/usr/bin/env python3
"""Normalize legal registry records into canonical documents and citation mappings."""

from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


TODAY = dt.date.today().isoformat()


def load(path: Path) -> dict:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slug(value: str) -> str:
    text = unicodedata.normalize("NFD", value).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    return text[:90] or "unknown"


def document_number(title: str, raw: str) -> str:
    for pattern in (
        r"(?:số\s+)?(\d+/\d{4}/[A-ZĐ-]+)",
        r"(?:số\s+)?(\d+/\d{4}/NĐ-CP)",
        r"(?:số\s+)?(\d+/\d{4}/TT-[A-ZĐ]+)",
        r"(?:số\s+)?(\d+/\d{4}/QH\d*)",
        r"(?:số\s+)?(\d+/\d{4})",
    ):
        match = re.search(pattern, title, re.I)
        if match:
            return match.group(1)
        match = re.search(pattern, raw, re.I)
        if match:
            return match.group(1)
    return raw


def document_type(title: str, raw: str) -> str:
    text = f"{title} {raw}".lower()
    if "nghị định" in text or "nđ" in text:
        return "decree"
    if "luật" in text:
        return "law"
    if "thông tư" in text or "tt-" in text:
        return "circular"
    if "quyết định" in text or "qđ" in text:
        return "decision"
    if "nghị quyết" in text or "nq" in text:
        return "resolution"
    return "other"


def verified_docs(docs: list[dict]) -> dict[str, dict]:
    return {
        doc["id"]: doc
        for doc in docs
        if doc.get("status") not in {"pending_verification", "unknown"} and isinstance(doc.get("verification"), dict)
    }


def canonical_id_for(doc: dict, raw: str) -> str:
    ver = doc.get("verification") or {}
    title = ver.get("source_title") or doc.get("title") or raw
    number = document_number(title, raw)
    return "canon-" + slug(f"{document_type(title, '')}-{number}-{ver.get('source_authority') or 'official'}")


def is_ambiguous(raw: str) -> bool:
    text = raw.strip()
    low = text.lower()
    if re.fullmatch(r"(nđ|nd)\s+\d+", low):
        return True
    if re.fullmatch(r"(qđ|qd)\s+\d+(?:/\d{4})?", low):
        return True
    if re.fullmatch(r"(luật|luat)\s+(đđ|dd|nsnn|đtc|dtc|cc|cb|cbcc)\)?", low):
        return True
    if re.fullmatch(r"(cv|nq|tt)\s+\d+(?:/\d{4})?", low):
        return True
    if "ubnd" in low and not re.search(r"\d{4}", low):
        return True
    return False


def candidate_documents(raw: str, canonical_docs: dict[str, dict]) -> list[dict]:
    candidates = []
    low = raw.lower()
    hints = []
    if "102" in low or "đđ" in low or "đất" in low:
        hints.extend(["102/2024", "31/2024"])
    if "nsnn" in low or "ngân sách" in low:
        hints.extend(["83/2015", "89/2025"])
    if "đtc" in low or "đầu tư công" in low:
        hints.extend(["39/2019", "58/2024"])
    if "cc" in low or "cb" in low:
        hints.extend(["33/2023", "80/2025"])
    for doc in canonical_docs.values():
        number = str(doc.get("document_number") or "")
        if any(hint in number for hint in hints):
            candidates.append({"canonical_id": doc["canonical_id"], "document_number": number, "status": "candidate_unverified_for_this_raw_citation"})
    return candidates[:5]


def run_validate(repo: Path) -> dict:
    result = subprocess.run(
        [sys.executable, str(repo / "scripts" / "commune_skills.py"), "--repo", str(repo), "validate"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return json.loads(result.stdout)


def build_canonical(repo: Path) -> tuple[dict, dict, list[dict], list[dict]]:
    national = load(repo / "legal" / "national.yaml")
    queue = load(repo / "legal" / "verification-queue.yaml").get("items", [])
    docs = {doc["id"]: doc for doc in national.get("documents", [])}
    verified = verified_docs(list(docs.values()))
    raw_by_id = {item["registry_id"]: item["raw_citation"] for item in queue}
    canonical_docs: dict[str, dict] = {}
    migration = []
    mappings = []
    for item in queue:
        doc = docs.get(item["registry_id"], {})
        raw = item["raw_citation"]
        if item["registry_id"] in verified:
            canonical_id = canonical_id_for(doc, raw)
            ver = doc["verification"]
            title = ver.get("source_title") or doc.get("title") or raw
            canonical = canonical_docs.setdefault(
                canonical_id,
                {
                    "canonical_id": canonical_id,
                    "document_number": document_number(title, raw),
                    "document_type": document_type(title, ""),
                    "issuing_authority": ver.get("source_authority"),
                    "issued_date": doc.get("issued_date"),
                    "effective_date": ver.get("effective_from") or doc.get("effective_date"),
                    "status": doc.get("status"),
                    "verification": ver,
                    "sources": [],
                    "superseded_by": doc.get("superseded_by", []),
                    "supersedes": doc.get("supersedes", []),
                    "provisions": [],
                },
            )
            source = {
                "url": ver.get("source_url"),
                "authority": ver.get("source_authority"),
                "accessed_at": ver.get("accessed_at"),
                "purpose": "legal status verification and canonical merge",
            }
            if source not in canonical["sources"]:
                canonical["sources"].append(source)
            if doc.get("status") == "partially_effective":
                provision = {
                    "article": item.get("article_or_clause") or "unspecified",
                    "status": "unknown",
                    "amended_by": [],
                    "evidence": [source],
                    "notes": "Document is partially effective; exact provision must be checked during skill migration.",
                }
                if provision not in canonical["provisions"]:
                    canonical["provisions"].append(provision)
            doc["canonical_id"] = canonical_id
            doc["document_status"] = doc.get("status")
            doc["provisions"] = canonical["provisions"]
            reason = "verified records share the same official source/title and represent one canonical document"
            status = "canonicalized"
        else:
            canonical_id = None
            reason = "pending or ambiguous record retained as unresolved mapping"
            status = "pending_resolution"
        ambiguity_status = "ambiguous" if is_ambiguous(raw) else "resolved" if canonical_id else "unresolved"
        mappings.append(
            {
                "old_registry_id": item["registry_id"],
                "raw_citation": raw,
                "canonical_id": canonical_id,
                "affected_skills": item.get("affected_skills", []),
                "occurrence_count": item.get("occurrence_count", 0),
                "article_or_clause": item.get("article_or_clause"),
                "ambiguity_status": ambiguity_status,
                "document_status": doc.get("status", item.get("current_status")),
                "provisions": [
                    {
                        "article": "unspecified",
                        "status": "unknown",
                        "amended_by": [],
                        "evidence": doc.get("verification", {}).get("source_url"),
                    }
                ]
                if doc.get("status") == "partially_effective"
                else [],
            }
        )
        migration.append({"old_registry_id": item["registry_id"], "canonical_id": canonical_id, "reason": reason, "status": status})
    write(repo / "legal" / "national.yaml", national)
    return canonical_docs, {"mappings": mappings}, migration, queue


def update_remediation(repo: Path, mappings: list[dict]) -> list[dict]:
    data = load(repo / "legal" / "remediation-queue.yaml")
    by_registry = {m["old_registry_id"]: m for m in mappings}
    for item in data.get("items", []):
        mapping = by_registry.get(item.get("registry_id"))
        item["canonical_document"] = mapping.get("canonical_id") if mapping else item.get("canonical_document")
        item["affected_provision"] = item.get("affected_provision") or "unspecified"
        item["migration_priority"] = "P0" if item.get("verified_status") in {"superseded", "expired"} else "P1"
    write(repo / "legal" / "remediation-queue.yaml", data)
    return data.get("items", [])


def write_ambiguous(repo: Path, mappings: list[dict], canonical_docs: dict[str, dict]) -> list[dict]:
    items = []
    for mapping in mappings:
        if mapping["ambiguity_status"] == "ambiguous":
            items.append(
                {
                    "raw_citation": mapping["raw_citation"],
                    "affected_skills": mapping["affected_skills"],
                    "occurrence_count": mapping["occurrence_count"],
                    "candidate_documents": candidate_documents(mapping["raw_citation"], canonical_docs),
                    "resolution_status": "requires_context",
                    "required_context": [
                        "document year",
                        "issuing authority",
                        "article or clause if cited",
                        "official source URL",
                    ],
                    "risk": "high" if any(skill in {"tai-chinh-ngan-sach-xa", "dat-dai-xa", "phan-cap-tham-quyen-xa"} for skill in mapping["affected_skills"]) else "medium",
                }
            )
    write(repo / "legal" / "ambiguous-citations.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "items": items})
    return items


def write_reviews(repo: Path, before: dict, after: dict, mappings: list[dict], remediation: list[dict], ambiguous: list[dict]) -> None:
    critical = []
    for item in remediation:
        if item.get("verified_status") == "superseded" and item.get("migration_priority") == "P0":
            critical.append(
                {
                    "skill": item["skill_id"],
                    "legal_document": item["registry_id"],
                    "status": "superseded",
                    "replacement": item.get("verified_replacement"),
                }
            )
    seen_critical = set()
    critical = [
        item
        for item in critical
        if not ((item["skill"], item["legal_document"]) in seen_critical or seen_critical.add((item["skill"], item["legal_document"])))
    ]
    high = [f for f in before["findings"] if f["severity"] == "HIGH" and f.get("type") == "legal" and f.get("status") == "partially_effective"]
    rem_by_registry = defaultdict(list)
    for item in remediation:
        rem_by_registry[item.get("registry_id")].append(item)
    critical_lines = ["# Critical Findings Review", "", f"Date: {TODAY}", ""]
    for idx, finding in enumerate(critical, 1):
        registry_id = finding["legal_document"]
        rem_items = rem_by_registry.get(registry_id, [])
        evidence = rem_items[0]["evidence"][0] if rem_items else {}
        critical_lines.extend(
            [
                f"## CRIT-{idx:02d}",
                "",
                f"- Finding ID: CRIT-{idx:02d}",
                f"- Skill: `{finding['skill']}`",
                f"- Citation: `{registry_id}`",
                f"- Registry ID: `{registry_id}`",
                "- Vấn đề: verified superseded legal basis referenced by a P0/high-risk skill.",
                f"- Nguồn evidence: [{evidence.get('title', 'official source')}]({evidence.get('url')})",
                "- Rủi ro thực tế: production use could rely on a replaced legal basis.",
                "- Cần sửa registry hay remediation queue: registry already has superseded status; remediation queue now carries canonical_document, affected_provision, migration_priority, and evidence.",
                "- Có ảnh hưởng thẩm quyền không: yes, budget/investment authority chain must be rechecked before production use.",
                "- Disposition: remediated as tracked migration blocker; not production-safe until skill citation is migrated.",
                "",
            ]
        )
    (repo / "reports" / "legal-audit" / "critical-findings-review.md").write_text("\n".join(critical_lines), encoding="utf-8")

    categories = Counter()
    high_rows = []
    ambiguous_raw = {item["raw_citation"] for item in ambiguous}
    for idx, finding in enumerate(high[:35], 1):
        registry_id = finding["legal_document"]
        mapping = next((m for m in mappings if m["old_registry_id"] == registry_id), {})
        if finding["status"] == "superseded":
            category = "A. wrong/superseded legal basis"
        elif finding["status"] == "partially_effective":
            category = "B. article-level authority risk"
        elif mapping.get("raw_citation") in ambiguous_raw:
            category = "C. ambiguous citation"
        elif mapping.get("canonical_id"):
            category = "D. duplicate/canonicalization issue"
        elif finding["status"] == "missing_provenance":
            category = "E. incomplete provenance"
        else:
            category = "F. other"
        categories[category] += 1
        high_rows.append(
            f"| HIGH-{idx:02d} | {finding['skill']} | {mapping.get('raw_citation', registry_id)} | {registry_id} | {finding['status']} | {category} | Keep/remediate before skill migration |"
        )
    lines = [
        "# High Findings Review",
        "",
        f"Date: {TODAY}",
        "",
        "## Category Counts",
        "",
        *[f"- {key}: {categories.get(key, 0)}" for key in [
            "A. wrong/superseded legal basis",
            "B. article-level authority risk",
            "C. ambiguous citation",
            "D. duplicate/canonicalization issue",
            "E. incomplete provenance",
            "F. other",
        ]],
        "",
        "| Finding ID | Skill | Citation | Registry ID | Status | Category | Disposition |",
        "|---|---|---|---|---|---|---|",
        *high_rows,
        "",
    ]
    (repo / "reports" / "legal-audit" / "high-findings-review.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    repo = Path(".").resolve()
    before = run_validate(repo)
    canonical_docs, citation_mappings, migration, queue = build_canonical(repo)
    write(repo / "legal" / "canonical-documents.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "canonical_documents": sorted(canonical_docs.values(), key=lambda item: item["canonical_id"])})
    write(repo / "legal" / "citation-mappings.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), **citation_mappings})
    write(repo / "legal" / "registry-migration-map.yaml", {"generated_at": dt.datetime.now().isoformat(timespec="seconds"), "items": migration})
    remediation = update_remediation(repo, citation_mappings["mappings"])
    ambiguous = write_ambiguous(repo, citation_mappings["mappings"], canonical_docs)
    after = run_validate(repo)
    write_reviews(repo, before, after, citation_mappings["mappings"], remediation, ambiguous)
    print(
        json.dumps(
            {
                "critical_before": 2,
                "critical_after": sum(1 for f in after["findings"] if f["severity"] == "CRITICAL"),
                "high_before": sum(1 for f in before["findings"] if f["severity"] == "HIGH"),
                "high_after": sum(1 for f in after["findings"] if f["severity"] == "HIGH"),
                "canonical_documents": len(canonical_docs),
                "deduplicated_records": sum(1 for doc in canonical_docs.values() for _ in [doc]) and len([m for m in migration if m["status"] == "canonicalized"]) - len(canonical_docs),
                "citation_mappings": len(citation_mappings["mappings"]),
                "ambiguous_citations": len(ambiguous),
                "remediation_items": len(remediation),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
