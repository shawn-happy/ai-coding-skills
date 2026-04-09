"""Tool implementations for Yuque MCP Server."""

# User tools
from .user import handle_yuque_get_user, yuque_get_user

# Search tools
from .search import handle_yuque_search, yuque_search

# Book tools
from .book import (
    handle_yuque_create_book,
    handle_yuque_get_book,
    handle_yuque_list_books,
    handle_yuque_update_book,
    yuque_create_book,
    yuque_get_book,
    yuque_list_books,
    yuque_update_book,
)

# Doc tools
from .doc import (
    handle_yuque_create_doc,
    handle_yuque_get_doc,
    handle_yuque_list_docs,
    handle_yuque_update_doc,
    yuque_create_doc,
    yuque_get_doc,
    yuque_list_docs,
    yuque_update_doc,
)

# TOC tools
from .toc import handle_yuque_get_toc, handle_yuque_update_toc, yuque_get_toc, yuque_update_toc

# Note tools
from .note import (
    handle_yuque_create_note,
    handle_yuque_get_note,
    handle_yuque_list_notes,
    handle_yuque_update_note,
    yuque_create_note,
    yuque_get_note,
    yuque_list_notes,
    yuque_update_note,
)

# All tools list
ALL_TOOLS = [
    # User
    yuque_get_user,
    # Search
    yuque_search,
    # Books
    yuque_list_books,
    yuque_get_book,
    yuque_create_book,
    yuque_update_book,
    # Docs
    yuque_list_docs,
    yuque_get_doc,
    yuque_create_doc,
    yuque_update_doc,
    # TOC
    yuque_get_toc,
    yuque_update_toc,
    # Notes
    yuque_list_notes,
    yuque_get_note,
    yuque_create_note,
    yuque_update_note,
]

# Tool handlers map
TOOL_HANDLERS = {
    "yuque_get_user": handle_yuque_get_user,
    "yuque_search": handle_yuque_search,
    "yuque_list_books": handle_yuque_list_books,
    "yuque_get_book": handle_yuque_get_book,
    "yuque_create_book": handle_yuque_create_book,
    "yuque_update_book": handle_yuque_update_book,
    "yuque_list_docs": handle_yuque_list_docs,
    "yuque_get_doc": handle_yuque_get_doc,
    "yuque_create_doc": handle_yuque_create_doc,
    "yuque_update_doc": handle_yuque_update_doc,
    "yuque_get_toc": handle_yuque_get_toc,
    "yuque_update_toc": handle_yuque_update_toc,
    "yuque_list_notes": handle_yuque_list_notes,
    "yuque_get_note": handle_yuque_get_note,
    "yuque_create_note": handle_yuque_create_note,
    "yuque_update_note": handle_yuque_update_note,
}

__all__ = [
    "ALL_TOOLS",
    "TOOL_HANDLERS",
    # User
    "yuque_get_user",
    "handle_yuque_get_user",
    # Search
    "yuque_search",
    "handle_yuque_search",
    # Books
    "yuque_list_books",
    "yuque_get_book",
    "yuque_create_book",
    "yuque_update_book",
    "handle_yuque_list_books",
    "handle_yuque_get_book",
    "handle_yuque_create_book",
    "handle_yuque_update_book",
    # Docs
    "yuque_list_docs",
    "yuque_get_doc",
    "yuque_create_doc",
    "yuque_update_doc",
    "handle_yuque_list_docs",
    "handle_yuque_get_doc",
    "handle_yuque_create_doc",
    "handle_yuque_update_doc",
    # TOC
    "yuque_get_toc",
    "yuque_update_toc",
    "handle_yuque_get_toc",
    "handle_yuque_update_toc",
    # Notes
    "yuque_list_notes",
    "yuque_get_note",
    "yuque_create_note",
    "yuque_update_note",
    "handle_yuque_list_notes",
    "handle_yuque_get_note",
    "handle_yuque_create_note",
    "handle_yuque_update_note",
]
