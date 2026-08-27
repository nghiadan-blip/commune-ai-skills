from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any


CHANGE_TYPES = {
    "new_document",
    "amended",
    "supplemented",
    "partially_repealed",
    "fully_repealed",
    "superseded",
    "expired",
    "authority_changed",
    "procedure_changed",
    "effective_date_changed",
    "provision_changed",
}

LIFECYCLE = [
    "detected",
    "candidate",
    "pending_verification",
    "verified",
    "impact_assessed",
    "remediation_required",
    "under_review",
    "updated",
    "tested",
    "approved",
    "released",
]

TERMINAL_LIFECYCLE = {"rejected", "blocked"}


class SourcePolicyError(ValueError):
    """Raised when a candidate or source violates legal source policy."""


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def load_jsonish(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else {}


def write_jsonish(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slug(value: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", value.lower()).strip("-")
    return cleaned or "unknown"


def fingerprint_parts(candidate: dict[str, Any]) -> list[str]:
    return [
        str(candidate.get("document_number") or ""),
        str(candidate.get("issued_date") or candidate.get("effective_date") or ""),
        str(candidate.get("issuing_authority") or ""),
        str(candidate.get("title") or ""),
        str(candidate.get("source_url") or ""),
        str(candidate.get("content_fingerprint") or ""),
    ]


def content_fingerprint(value: str | bytes) -> str:
    payload = value.encode("utf-8") if isinstance(value, str) else value
    return hashlib.sha256(payload).hexdigest()


def candidate_fingerprint(candidate: dict[str, Any]) -> str:
    joined = "|".join(fingerprint_parts(candidate))
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


def change_id_for(candidate: dict[str, Any], change_type: str | None = None, old_document: str | None = None) -> str:
    digest = candidate_fingerprint(candidate)[:12]
    label = candidate.get("document_number") or candidate.get("title") or candidate.get("source_url") or "candidate"
    prefix = slug(f"{change_type or 'candidate'}-{old_document or ''}-{label}")[:72]
    return f"chg-{prefix}-{digest}"


def normalize_document_type(value: str | None) -> str | None:
    if not value:
        return None
    text = value.strip().lower()
    aliases = {
        "law": "law",
        "luat": "law",
        "decree": "decree",
        "nghi dinh": "decree",
        "decision": "decision",
        "quyet dinh": "decision",
        "circular": "circular",
        "thong tu": "circular",
        "resolution": "resolution",
        "nghi quyet": "resolution",
        "official letter": "official_letter",
        "cong van": "official_letter",
    }
    return aliases.get(text, text.replace(" ", "_"))


def infer_change_type(candidate: dict[str, Any]) -> str:
    explicit = candidate.get("change_type")
    if explicit:
        if explicit not in CHANGE_TYPES:
            raise SourcePolicyError(f"Unsupported change_type: {explicit}")
        return explicit
    return "new_document"


def normalize_candidate(candidate: dict[str, Any]) -> dict[str, Any]:
    normalized = {**candidate}
    normalized["document_type"] = normalize_document_type(normalized.get("document_type"))
    normalized.setdefault("detected_at", utc_now())
    normalized.setdefault("verification_status", "pending_verification")
    normalized.setdefault("identity_status", "unresolved")
    normalized.setdefault("lifecycle_status", "candidate")
    normalized.setdefault("raw_metadata", {})
    normalized["content_fingerprint"] = normalized.get("content_fingerprint") or content_fingerprint(
        json.dumps(normalized.get("raw_metadata", {}), ensure_ascii=False, sort_keys=True)
    )
    normalized["fingerprint"] = candidate_fingerprint(normalized)
    normalized["change_type"] = infer_change_type(normalized)
    return normalized


def can_verify_with_tier(source_tier: int) -> bool:
    return source_tier == 1


def assert_tier_allows_verification(candidate: dict[str, Any]) -> None:
    tier = int(candidate.get("source_tier") or 3)
    if candidate.get("verification_status") == "verified" and not can_verify_with_tier(tier):
        raise SourcePolicyError("Only Tier 1 evidence can verify a change without separate human review.")


def transition_allowed(old: str, new: str, *, has_evidence: bool = False) -> bool:
    if old in TERMINAL_LIFECYCLE:
        return new == old
    if new in TERMINAL_LIFECYCLE:
        return True
    if old == "candidate" and new == "verified" and not has_evidence:
        return False
    try:
        old_index = LIFECYCLE.index(old)
        new_index = LIFECYCLE.index(new)
    except ValueError:
        return False
    return new_index == old_index or new_index == old_index + 1


@dataclass
class Candidate:
    title: str | None = None
    document_number: str | None = None
    document_type: str | None = None
    issuing_authority: str | None = None
    jurisdiction: str | None = None
    issued_date: str | None = None
    effective_date: str | None = None
    source_url: str | None = None
    source_id: str | None = None
    source_tier: int = 3
    detected_at: str = field(default_factory=utc_now)
    raw_metadata: dict[str, Any] = field(default_factory=dict)
    content_fingerprint: str | None = None
    change_type: str | None = None
    old_document: str | None = None
    affected_provisions: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return normalize_candidate(asdict(self))


class SourceAdapter:
    source_type = "base"

    def __init__(self, source: dict[str, Any]):
        self.source = source

    def candidates(self, payload: str | None = None) -> list[dict[str, Any]]:
        raise NotImplementedError

    def base_candidate(self, **values: Any) -> Candidate:
        return Candidate(
            source_id=self.source.get("source_id"),
            source_tier=int(self.source.get("source_tier") or 3),
            jurisdiction=values.pop("jurisdiction", self.source.get("jurisdiction")),
            issuing_authority=values.pop("issuing_authority", self.source.get("authority")),
            **values,
        )
