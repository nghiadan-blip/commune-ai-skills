"""Legal source adapters for the Commune AI Skills platform."""

from .base import Candidate, SourceAdapter, SourcePolicyError
from .manual import ManualSourceAdapter
from .official_web import OfficialWebSourceAdapter
from .uploaded_file import UploadedFileSourceAdapter

__all__ = [
    "Candidate",
    "ManualSourceAdapter",
    "OfficialWebSourceAdapter",
    "SourceAdapter",
    "SourcePolicyError",
    "UploadedFileSourceAdapter",
]
