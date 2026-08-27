from __future__ import annotations

from typing import Any

from .base import SourceAdapter


class OfficialWebSourceAdapter(SourceAdapter):
    source_type = "official_web"

    def candidates(self, payload: str | None = None) -> list[dict[str, Any]]:
        if not payload:
            return []
        candidate = self.base_candidate(
            title=payload,
            source_url=payload if payload.startswith(("http://", "https://")) else self.source.get("base_url"),
            raw_metadata={"discovery_signal": payload},
        ).to_dict()
        candidate["source_type"] = "official_web"
        candidate["verification_required"] = True
        return [candidate]
