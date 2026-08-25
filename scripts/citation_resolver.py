#!/usr/bin/env python3
"""Citation normalization and candidate ranking helpers."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass


TYPE_ALIASES = {
    "decree": ("NĐ", "ND", "Nghị định", "Nghi dinh"),
    "law": ("Luật", "Luat"),
    "decision": ("QĐ", "QD", "Quyết định", "Quyet dinh"),
    "circular": ("TT", "Thông tư", "Thong tu"),
    "resolution": ("NQ", "Nghị quyết", "Nghi quyet"),
    "official_letter": ("CV", "Công văn", "Cong van"),
}

TYPE_AUTHORITY = {
    "decree": "government",
    "law": "national_assembly",
    "decision": None,
    "circular": None,
    "resolution": None,
    "official_letter": None,
}

CANONICAL_SUFFIX = {
    "decree": "NĐ-CP",
    "law": "QH",
    "decision": "QĐ",
    "circular": "TT",
    "resolution": "NQ",
}

FIELD_HINTS = {
    "dat-dai": "land",
    "qsd-dat": "land",
    "xay-dung": "construction",
    "ngan-sach": "finance",
    "dau-tu-cong": "public_investment",
    "can-bo-cong-chuc": "personnel",
    "khoang-san": "minerals",
    "khieu-nai": "complaints",
    "to-cao": "complaints",
    "van-ban": "records",
}

ARTICLE_PATTERN = re.compile(r"\bĐiều\s+(\d+[a-zA-Z]?)", re.I)
CLAUSE_PATTERN = re.compile(r"\b(?:khoản|Khoản)\s+(\d+[a-zA-Z]?)", re.I)
YEAR_PATTERN = re.compile(r"\b(20\d{2}|19\d{2})\b")


@dataclass(frozen=True)
class ParsedCitation:
    raw_citation: str
    document_type: str | None
    number: str | None
    year: str | None
    authority: str | None
    title: str | None
    resolution_status: str
    malformed: bool
    reasons: tuple[str, ...]

    def as_dict(self) -> dict:
        return {
            "document_type": self.document_type,
            "number": self.number,
            "year": self.year,
            "authority": self.authority,
            "title": self.title,
            "resolution_status": self.resolution_status,
            "malformed": self.malformed,
            "reasons": list(self.reasons),
        }


def strip_accents(value: str) -> str:
    value = value.replace("Đ", "D").replace("đ", "d")
    return unicodedata.normalize("NFD", value).encode("ascii", "ignore").decode("ascii")


def normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip())


def detect_document_type(raw: str) -> str | None:
    text = normalize_text(raw)
    ascii_text = strip_accents(text).lower()
    for doc_type, aliases in TYPE_ALIASES.items():
        for alias in aliases:
            alias_ascii = strip_accents(alias).lower()
            if ascii_text.startswith(alias_ascii.lower()):
                return doc_type
    suffix = re.search(r"/(ND-CP|QH\d*|QD-[A-Z]+|TT-[A-Z]+|NQ-[A-Z]+)", ascii_text.upper(), re.I)
    if suffix:
        marker = strip_accents(suffix.group(1)).upper()
        if marker.startswith("ND"):
            return "decree"
        if marker.startswith("QH"):
            return "law"
        if marker.startswith("QD"):
            return "decision"
        if marker.startswith("TT"):
            return "circular"
        if marker.startswith("NQ"):
            return "resolution"
    return None


def parse_citation(raw: str) -> ParsedCitation:
    text = normalize_text(raw).strip("()[];,.")
    doc_type = detect_document_type(text)
    reasons = []
    number = None
    year = None
    full = re.search(r"\b(\d{1,4})/(\d{4})(?:/[A-ZĐ0-9-]+)?", text, re.I)
    if full:
        number, year = full.group(1), full.group(2)
    else:
        bare = re.search(r"\b(?:NĐ|ND|QĐ|QD|NQ|CV|TT|Luật|Luat|Nghị định|Nghi dinh|Quyết định|Quyet dinh|Nghị quyết|Nghi quyet|Thông tư|Thong tu)\s+(\d{1,4})\b", text, re.I)
        if bare:
            number = bare.group(1)
        year_match = re.search(r"\b(20\d{2}|19\d{2})\b", text)
        if year_match:
            year = year_match.group(1)
    if not doc_type:
        reasons.append("missing document type")
    if not number and doc_type not in {"law"}:
        reasons.append("missing document number")
    if not year:
        reasons.append("missing year")
    authority = TYPE_AUTHORITY.get(doc_type)
    if doc_type in {"decision", "circular", "resolution", "official_letter"}:
        if re.search(r"UBND", text, re.I):
            authority = "local_people_committee"
        elif re.search(r"QH", text, re.I):
            authority = "national_assembly"
        elif re.search(r"BNNMT|BTNMT|BNV|BTC|BYT|BXD", text, re.I):
            authority = "ministry"
        else:
            reasons.append("missing issuing authority")
    malformed = bool(re.search(r"[←—]|mới nhất|sau\s+NĐ", text, re.I))
    if malformed:
        reasons.append("contains explanatory text or non-citation marker")
    status = "normalized" if doc_type and number and year and not malformed else "ambiguous"
    return ParsedCitation(
        raw_citation=raw,
        document_type=doc_type,
        number=number,
        year=year,
        authority=authority,
        title=None,
        resolution_status=status,
        malformed=malformed,
        reasons=tuple(reasons),
    )


def canonical_number_parts(document_number: str) -> tuple[str | None, str | None]:
    match = re.search(r"\b(\d{1,4})/(\d{4})", document_number or "")
    if not match:
        return None, None
    return match.group(1), match.group(2)


def context_fields(skill_ids: list[str]) -> list[str]:
    fields = []
    for skill_id in skill_ids:
        for hint, field in FIELD_HINTS.items():
            if hint in skill_id and field not in fields:
                fields.append(field)
    return fields


def extract_year(text: str) -> str | None:
    matches = YEAR_PATTERN.findall(text or "")
    return matches[0] if matches else None


def extract_authority(text: str) -> str | None:
    value = text or ""
    if re.search(r"UBND\s+(?:tỉnh|xã|huyện)|Ủy ban nhân dân", value, re.I):
        return "local_people_committee"
    if re.search(r"Chính phủ", value, re.I):
        return "government"
    if re.search(r"Quốc hội", value, re.I):
        return "national_assembly"
    if re.search(r"BNNMT|BTNMT|BNV|BTC|BYT|BXD|Bộ ", value, re.I):
        return "ministry"
    return None


def extract_locality(text: str) -> str | None:
    value = text or ""
    for pattern in (r"Nghệ An", r"Nghĩa Lâm", r"UBND tỉnh\s+([A-ZĐÂĂÊÔƠƯ][^\n,.;]+)"):
        match = re.search(pattern, value)
        if match:
            return match.group(0)
    return None


def extract_article_clause(text: str) -> tuple[str | None, str | None]:
    article = ARTICLE_PATTERN.search(text or "")
    clause = CLAUSE_PATTERN.search(text or "")
    return (f"Điều {article.group(1)}" if article else None, f"khoản {clause.group(1)}" if clause else None)


def enrich_parsed_from_context(parsed: ParsedCitation, context: str) -> dict:
    year = parsed.year or extract_year(context)
    authority = parsed.authority or extract_authority(context)
    article, clause = extract_article_clause(context)
    title_hint = None
    title_match = re.search(r"((?:Luật|Nghị định|Quyết định|Thông tư|Nghị quyết|Công văn)[^\n.;]{0,120})", context or "", re.I)
    if title_match:
        title_hint = normalize_text(title_match.group(1))
    reasons = list(parsed.reasons)
    if parsed.year is None and year:
        reasons = [reason for reason in reasons if reason != "missing year"]
    if parsed.authority is None and authority:
        reasons = [reason for reason in reasons if reason != "missing issuing authority"]
    return {
        "document_type": parsed.document_type,
        "number": parsed.number,
        "year": year,
        "authority": authority,
        "locality": extract_locality(context),
        "title_hint": title_hint,
        "article": article,
        "clause": clause,
        "reasons": reasons,
    }


def confidence(score: float, reasons: list[str]) -> dict:
    score = max(0.0, min(1.0, round(score, 2)))
    if score >= 0.95:
        level = "high"
    elif score >= 0.80:
        level = "medium"
    else:
        level = "low"
    return {"score": score, "level": level, "reasons": reasons}


def rank_candidates(parsed: ParsedCitation, canonical_docs: list[dict], skill_ids: list[str]) -> tuple[list[dict], int]:
    ranked = []
    wrong_type_removed = 0
    fields = context_fields(skill_ids)
    for doc in canonical_docs:
        doc_type = doc.get("document_type")
        if parsed.document_type and doc_type != parsed.document_type:
            wrong_type_removed += 1
            continue
        doc_number, doc_year = canonical_number_parts(doc.get("document_number", ""))
        if parsed.number and doc_number != parsed.number:
            continue
        if parsed.year and doc_year != parsed.year:
            continue
        score = 0.35
        reasons = []
        if parsed.document_type and doc_type == parsed.document_type:
            score += 0.25
            reasons.append("document type matches")
        if parsed.number and doc_number == parsed.number:
            score += 0.25
            reasons.append("number matches")
        if parsed.year and doc_year == parsed.year:
            score += 0.25
            reasons.append("year matches")
        if fields:
            title = (doc.get("verification", {}).get("source_title") or "").lower()
            if any(field.replace("_", " ") in title or field in title for field in fields):
                score += 0.05
                reasons.append("skill context ranks this candidate higher")
            else:
                reasons.append("skill context does not confirm field")
        ranked.append(
            {
                "canonical_id": doc.get("canonical_id"),
                "document_number": doc.get("document_number"),
                "document_type": doc_type,
                "status": "candidate_only_not_verified_for_raw_citation",
                "confidence": confidence(score, reasons),
            }
        )
    ranked.sort(key=lambda item: item["confidence"]["score"], reverse=True)
    return ranked, wrong_type_removed


def queue_bucket(parsed: ParsedCitation, candidates: list[dict]) -> str:
    if parsed.malformed or not parsed.document_type or not parsed.number:
        return "MANUAL_REVIEW"
    if not parsed.year:
        return "INSUFFICIENT_CONTEXT"
    if parsed.document_type in {"decision", "resolution", "official_letter"} and not parsed.authority:
        return "INSUFFICIENT_CONTEXT"
    if candidates and candidates[0]["confidence"]["score"] >= 0.95:
        return "HIGH_CONFIDENCE_REVIEW"
    if parsed.resolution_status == "normalized":
        return "AUTO_NORMALIZED"
    return "MANUAL_REVIEW"
