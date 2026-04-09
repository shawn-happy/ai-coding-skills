"""Pydantic models for Yuque API types."""

from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class User(BaseModel):
    """User information from Yuque API."""

    id: int
    type: str
    login: str
    name: str
    description: Optional[str] = None
    avatar_url: Optional[str] = Field(None, alias="avatar_url")
    created_at: str
    updated_at: str
    organizations: Optional[list[dict[str, Any]]] = None
    pinned_repos: Optional[list[dict[str, Any]]] = Field(None, alias="pinned_repos")

    class Config:
        populate_by_name = True


class Repo(BaseModel):
    """Repository/Book metadata from Yuque API."""

    id: int
    type: str
    slug: str
    name: str
    user_id: int
    user_login: str
    user_name: str
    description: Optional[str] = None
    visibility: str
    public: int = 1
    pinned: int = 0
    comment_status: str
    created_at: str
    updated_at: str
    namespace: str
    avatar_url: Optional[str] = Field(None, alias="avatar_url")

    class Config:
        populate_by_name = True


class DocSummary(BaseModel):
    """Document summary without body content."""

    id: int
    type: str
    title: str
    slug: str
    word_count: int
    created_at: str
    updated_at: str
    created_by: str
    updated_by: str
    format: str
    editor: str
    published_at: Optional[str] = None
    published_by: Optional[str] = None
    view_count: int
    like_count: int
    comment_count: int
    summary: Optional[str] = None
    description: Optional[str] = None
    cover: Optional[str] = None
    custom_description: Optional[str] = Field(None, alias="custom_description")

    class Config:
        populate_by_name = True


class Doc(DocSummary):
    """Full document with body content."""

    body: str
    body_draft: Optional[str] = Field(None, alias="body_draft")
    body_lake: Optional[str] = Field(None, alias="body_lake")
    content_updated_at: str = Field(..., alias="content_updated_at")


class TocItem(BaseModel):
    """Table of contents item."""

    id: int
    title: str
    type: str = "DOC"
    slug: str = ""
    url: str = ""
    uuid: str = ""
    draft: bool = False
    children: Optional[list["TocItem"]] = None
    depth: int = 0

    class Config:
        populate_by_name = True


class Note(BaseModel):
    """Note metadata from Yuque API."""

    id: int
    type: str
    slug: str
    title: str
    body: str
    created_at: str
    updated_at: str
    word_count: int
    published_at: Optional[str] = None
    like_count: int
    comment_count: int
    user_id: int
    user_login: str
    user_name: str
    user_avatar_url: Optional[str] = Field(None, alias="user_avatar_url")

    class Config:
        populate_by_name = True


# Request models for create/update operations


class CreateBookRequest(BaseModel):
    """Request model for creating a book."""

    name: str
    slug: str
    description: Optional[str] = None
    public: int = 1
    type: str = "Book"


class UpdateBookRequest(BaseModel):
    """Request model for updating a book."""

    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    public: Optional[int] = None
    logo: Optional[str] = None


class CreateDocRequest(BaseModel):
    """Request model for creating a document."""

    title: str
    slug: Optional[str] = None
    type: str = "Doc"
    format: str = "markdown"
    body: str = ""
    parent_id: Optional[int] = None
    editor: str = "markdown"


class UpdateDocRequest(BaseModel):
    """Request model for updating a document."""

    title: Optional[str] = None
    slug: Optional[str] = None
    body: Optional[str] = None
    format: Optional[str] = None
    published: Optional[bool] = None


class TocItemRequest(BaseModel):
    """Request request model for TOC items."""

    title: str
    type: str = "DOC"
    slug: str = ""
    url: str = ""
    uuid: str = ""
    children: Optional[list["TocItemRequest"]] = None


class UpdateTocRequest(BaseModel):
    """Request model for updating TOC."""

    toc: list[TocItemRequest]


class CreateNoteRequest(BaseModel):
    """Request model for creating a note."""

    title: str
    body: str
    format: str = "markdown"


class UpdateNoteRequest(BaseModel):
    """Request model for updating a note."""

    title: Optional[str] = None
    body: Optional[str] = None
    format: Optional[str] = None
    published: Optional[bool] = None


class SearchRequest(BaseModel):
    """Request model for search."""

    q: str
    type: str = "doc"
    limit: int = 20


class SearchItem(BaseModel):
    """Search result item."""

    id: int
    type: str
    title: str
    summary: Optional[str] = None
    url: str
    description: Optional[str] = None
    book_id: Optional[int] = None
    book_name: Optional[str] = None
    book_namespace: Optional[str] = None

    class Config:
        populate_by_name = True
