"""AI-friendly data formatting utilities."""

import json
from typing import Any

from ..services.models import Doc, DocSummary, Note, Repo, TocItem, User


def _to_json(data: Any) -> str:
    """Convert data to JSON string.

    Args:
        data: Data to convert

    Returns:
        JSON string
    """
    return json.dumps(data, ensure_ascii=False, indent=2)


def format_user(user: User) -> str:
    """Format user data for AI consumption.

    Strips noisy fields and returns a concise representation.

    Args:
        user: User object

    Returns:
        Formatted user data as JSON string
    """
    data = {
        "id": user.id,
        "login": user.login,
        "name": user.name,
        "description": user.description,
        "avatar_url": user.avatar_url,
    }
    return _to_json(data)


def format_repo(repo: Repo) -> str:
    """Format repository/book data for AI consumption.

    Args:
        repo: Repository object

    Returns:
        Formatted repository data as JSON string
    """
    data = {
        "id": repo.id,
        "slug": repo.slug,
        "name": repo.name,
        "description": repo.description,
        "namespace": repo.namespace,
        "visibility": repo.visibility,
        "public": repo.public == 1,
        "user_login": repo.user_login,
        "user_name": repo.user_name,
    }
    return _to_json(data)


def format_doc_summary(doc: DocSummary) -> str:
    """Format document summary without body content.

    Args:
        doc: Document summary object

    Returns:
        Formatted document summary as JSON string
    """
    data = {
        "id": doc.id,
        "slug": doc.slug,
        "title": doc.title,
        "word_count": doc.word_count,
        "view_count": doc.view_count,
        "like_count": doc.like_count,
        "comment_count": doc.comment_count,
        "summary": doc.summary,
        "description": doc.description,
        "created_at": doc.created_at,
        "updated_at": doc.updated_at,
    }
    return _to_json(data)


def format_doc(doc: Doc) -> str:
    """Format full document with body content.

    Args:
        doc: Document object with body

    Returns:
        Formatted document as JSON string
    """
    data = {
        "id": doc.id,
        "slug": doc.slug,
        "title": doc.title,
        "body": doc.body,
        "word_count": doc.word_count,
        "format": doc.format,
        "created_at": doc.created_at,
        "updated_at": doc.updated_at,
        "content_updated_at": doc.content_updated_at,
    }
    return _to_json(data)


def format_toc(toc_items: list[TocItem]) -> str:
    """Format table of contents items.

    Flattens nested structure for easier AI consumption.

    Args:
        toc_items: List of TOC items

    Returns:
        Formatted TOC as JSON string
    """
    flattened = []

    def flatten_items(items: list[TocItem], depth: int = 0) -> None:
        for item in items:
            flattened.append(
                {
                    "id": item.id,
                    "title": item.title,
                    "type": item.type,
                    "slug": item.slug,
                    "url": item.url,
                    "depth": depth,
                }
            )
            if item.children:
                flatten_items(item.children, depth + 1)

    flatten_items(toc_items)
    return _to_json(flattened)


def format_note(note: Note) -> str:
    """Format note data for AI consumption.

    Args:
        note: Note object

    Returns:
        Formatted note data as JSON string
    """
    data = {
        "id": note.id,
        "slug": note.slug,
        "title": note.title,
        "body": note.body,
        "word_count": note.word_count,
        "like_count": note.like_count,
        "comment_count": note.comment_count,
        "created_at": note.created_at,
        "updated_at": note.updated_at,
    }
    return _to_json(data)
