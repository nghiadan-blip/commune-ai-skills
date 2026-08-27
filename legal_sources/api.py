from __future__ import annotations

from .official_web import OfficialWebSourceAdapter


class ApiSourceAdapter(OfficialWebSourceAdapter):
    source_type = "api"
