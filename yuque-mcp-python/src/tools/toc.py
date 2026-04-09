"""TOC (Table of Contents) tool implementations."""

from typing import Any

from mcp.server.models import Tool, TextContent
from pydantic import BaseModel

from ..services import UpdateTocRequest, YuqueClient
from ..utils.format import format_toc


class YuqueGetTocInput(BaseModel):
    """Input for yuque_get_toc tool."""

    repo_id: int


yuque_get_toc = Tool(
    name="yuque_get_toc",
    description="Get table of contents for a book",
    inputSchema=YuqueGetTocInput.model_json_schema(),
)


class YuqueUpdateTocInput(BaseModel):
    """Input for yuque_update_toc tool."""

    repo_id: int
    toc: list[dict[str, Any]]


yuque_update_toc = Tool(
    name="yuque_update_toc",
    description="Update table of contents for a book",
    inputSchema=YuqueUpdateTocInput.model_json_schema(),
)


async def handle_yuque_get_toc(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_get_toc tool call."""
    input_data = YuqueGetTocInput(**args)
    toc_items = await client.get_toc(repo_id=input_data.repo_id)
    return [TextContent(type="text", text=format_toc(toc_items))]


async def handle_yuque_update_toc(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_update_toc tool call."""
    input_data = YuqueUpdateTocInput(**args)
    request = UpdateTocRequest(toc=input_data.toc)
    toc_items = await client.update_toc(repo_id=input_data.repo_id, request=request)
    return [TextContent(type="text", text=format_toc(toc_items))]


__all__ = [
    "yuque_get_toc",
    "yuque_update_toc",
    "handle_yuque_get_toc",
    "handle_yuque_update_toc",
]
