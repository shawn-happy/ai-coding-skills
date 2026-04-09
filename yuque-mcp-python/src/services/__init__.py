"""Yuque API services."""

from .models import (
    Book,
    CreateBookRequest,
    CreateDocRequest,
    CreateNoteRequest,
    Doc,
    DocSummary,
    Note,
    Repo,
    SearchItem,
    SearchRequest,
    TocItem,
    UpdateBookRequest,
    UpdateDocRequest,
    UpdateNoteRequest,
    UpdateTocRequest,
    User,
)
from .yuque_client import YuqueClient, YuqueClientError

__all__ = [
    # Models
    "User",
    "Repo",
    "DocSummary",
    "Doc",
    "TocItem",
    "Note",
    "CreateBookRequest",
    "UpdateBookRequest",
    "CreateDocRequest",
    "UpdateDocRequest",
    "UpdateTocRequest",
    "CreateNoteRequest",
    "UpdateNoteRequest",
    "SearchRequest",
    "SearchItem",
    # Client
    "YuqueClient",
    "YuqueClientError",
]
