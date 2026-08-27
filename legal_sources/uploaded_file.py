from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .base import SourceAdapter, content_fingerprint


class UploadedFileSourceAdapter(SourceAdapter):
    source_type = "uploaded_file"

    def candidates(self, payload: str | None = None) -> list[dict[str, Any]]:
        if not payload:
            return []
        path = Path(payload)
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="ignore")
        metadata: dict[str, Any]
        try:
            metadata = json.loads(text) if text.strip().startswith(("{", "[")) else {}
        except json.JSONDecodeError:
            metadata = {}
        if isinstance(metadata, list):
            metadata = {"items": metadata}
        candidate = self.base_candidate(
            title=metadata.get("title") or path.name,
            document_number=metadata.get("document_number"),
            document_type=metadata.get("document_type"),
            issuing_authority=metadata.get("issuing_authority") or "pending_verification",
            jurisdiction=metadata.get("jurisdiction") or self.source.get("jurisdiction"),
            issued_date=metadata.get("issued_date"),
            effective_date=metadata.get("effective_date"),
            source_url=metadata.get("source_url"),
            raw_metadata={"file_name": path.name, "metadata": metadata},
            content_fingerprint=content_fingerprint(raw),
            change_type=metadata.get("change_type"),
            old_document=metadata.get("old_document"),
            affected_provisions=metadata.get("affected_provisions", []),
        ).to_dict()
        candidate["source_type"] = "uploaded_file"
        candidate["verification_required"] = True
        candidate["authoritative"] = False
        return [candidate]
