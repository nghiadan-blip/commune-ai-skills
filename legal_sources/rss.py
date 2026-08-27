from __future__ import annotations

from .official_web import OfficialWebSourceAdapter


class RssSourceAdapter(OfficialWebSourceAdapter):
    source_type = "rss"
