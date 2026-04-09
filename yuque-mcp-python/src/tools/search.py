"""Search tool implementations."""

from typing import Any

from mcp.server.models import Tool, TextContent
from pydantic import BaseModel

from ..services import YuqueClient


class YuqueSearchInput(BaseModel):
    """Input for yuque_search tool."""

    q: str
    type: str = "doc"
    limit: int = 20


yuque_search = Tool(
    name="yuque_search",
    description="Search across books, docs, and notes in Yuque",
    inputSchema=YuqueSearchInput.model_json_schema(),
)


async def handle_yuque_search(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_search tool call.

    Args:
        client: Yuque API client
        args: Tool arguments containing query, type, and limit

    Returns:
        Search results as text content
    """
    import json

    input_data = YuqueSearchInput(**args)
    results = await client.search(
        q=input_data.q,
        type=input_data.type,
        limit=input_data.limit,
    )

    formatted_results = [
        {
            "id": r.id,
            "type": r.type,
            "title": r.title,
            "summary": r.summary,
            "url": r.url,
            "book_name": r.book_name,
            "book_namespace": r.book_namespace,
        }
        for r in results
    ]

    return [
        TextContent(
            type="text",
            text=json.dumps(formatted_results, ensure_ascii=False, indent=2),
        )
    ]


__all__ = [
    "yuque_search",
    "handle_yuque_search",
]
