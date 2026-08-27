from __future__ import annotations

import json
from typing import Any

from .base import SourceAdapter


class ManualSourceAdapter(SourceAdapter):
    source_type = "manual_url"

    def candidates(self, payload: str | None = None) -> list[dict[str, Any]]:
        if not payload:
            return []
        try:
            data = json.loads(payload)
        except json.JSONDecodeError:
            data = {"source_url": payload, "title": payload}
        if isinstance(data, list):
            records = data
        else:
            records = [data]
        candidates = []
        for record in records:
            candidate = self.base_candidate(
                title=record.get("title") or record.get("source_url"),
                document_number=record.get("document_number"),
                document_type=record.get("document_type"),
                issuing_authority=record.get("issuing_authority") or self.source.get("authority"),
                jurisdiction=record.get("jurisdiction") or self.source.get("jurisdiction"),
                issued_date=record.get("issued_date"),
                effective_date=record.get("effective_date"),
                source_url=record.get("source_url") or record.get("url"),
                raw_metadata=record,
                change_type=record.get("change_type"),
                old_document=record.get("old_document"),
                affected_provisions=record.get("affected_provisions", []),
            )
            data = candidate.to_dict()
            data["source_type"] = "manual_url"
            data["verification_required"] = True
            candidates.append(data)
        return candidates
