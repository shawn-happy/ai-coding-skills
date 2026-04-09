"""Document tool implementations."""

from typing import Any

from mcp.server.models import Tool, TextContent
from pydantic import BaseModel

from ..services import YuqueClient, CreateDocRequest, UpdateDocRequest
from ..utils.format import format_doc, format_doc_summary


class YuqueListDocsInput(BaseModel):
    """Input for yuque_list_docs tool."""

    repo_id: int


yuque_list_docs = Tool(
    name="yuque_list_docs",
    description="List documents in a book (knowledge base)",
    inputSchema=YuqueListDocsInput.model_json_schema(),
)


class YuqueGetDocInput(BaseModel):
    """Input for yuque_get_doc tool."""

    repo_id: int
    doc_id: int


yuque_get_doc = Tool(
    name="yuque_get_doc",
    description="Get a document by ID with full content",
    inputSchema=YuqueGetDocInput.model_json_schema(),
)


class YuqueCreateDocInput(BaseModel):
    """Input for yuque_create_doc tool."""

    repo_id: int
    title: str
    slug: str | None = None
    type: str = "Doc"
    format: str = "markdown"
    body: str = ""
    parent_id: int | None = None
    editor: str = "markdown"


yuque_create_doc = Tool(
    name="yuque_create_doc",
    description="Create a new document in a book",
    inputSchema=YuqueCreateDocInput.model_json_schema(),
)


class YuqueUpdateDocInput(BaseModel):
    """Input for yuque_update_doc tool."""

    repo_id: int
    doc_id: int
    title: str | None = None
    slug: str | None = None
    body: str | None = None
    format: str | None = None
    published: bool | None = None


yuque_update_doc = Tool(
    name="yuque_update_doc",
    description="Update an existing document",
    inputSchema=YuqueUpdateDocInput.model_json_schema(),
)


async def handle_yuque_list_docs(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_list_docs tool call."""
    import json

    input_data = YuqueListDocsInput(**args)
    docs = await client.list_docs(repo_id=input_data.repo_id)
    formatted = [format_doc_summary(doc) for doc in docs]
    return [TextContent(type="text", text=json.dumps(formatted, ensure_ascii=False, indent=2))]


async def handle_yuque_get_doc(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_get_doc tool call."""
    input_data = YuqueGetDocInput(**args)
    doc = await client.get_doc(repo_id=input_data.repo_id, doc_id=input_data.doc_id)
    return [TextContent(type="text", text=format_doc(doc))]


async def handle_yuque_create_doc(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_create_doc tool call."""
    input_data = YuqueCreateDocInput(**args)
    request = CreateDocRequest(
        title=input_data.title,
        slug=input_data.slug,
        type=input_data.type,
        format=input_data.format,
        body=input_data.body,
        parent_id=input_data.parent_id,
        editor=input_data.editor,
    )
    doc = await client.create_doc(repo_id=input_data.repo_id, request=request)
    return [TextContent(type="text", text=format_doc(doc))]


async def handle_yuque_update_doc(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_update_doc tool call."""
    input_data = YuqueUpdateDocInput(**args)
    request = UpdateDocRequest(
        title=input_data.title,
        slug=input_data.slug,
        body=input_data.body,
        format=input_data.format,
        published=input_data.published,
    )
    doc = await client.update_doc(
        repo_id=input_data.repo_id,
        doc_id=input_data.doc_id,
        request=request,
    )
    return [TextContent(type="text", text=format_doc(doc))]


__all__ = [
    "yuque_list_docs",
    "yuque_get_doc",
    "yuque_create_doc",
    "yuque_update_doc",
    "handle_yuque_list_docs",
    "handle_yuque_get_doc",
    "handle_yuque_create_doc",
    "handle_yuque_update_doc",
]
