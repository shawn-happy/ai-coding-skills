"""User tool implementations."""

from typing import Any

from mcp.server.models import Tool, TextContent
from pydantic import BaseModel

from ..services import YuqueClient
from ..utils.format import format_user


class YuqueGetUserInput(BaseModel):
    """Input for yuque_get_user tool."""

    pass  # No parameters needed


yuque_get_user = Tool(
    name="yuque_get_user",
    description="Get current authenticated user information from Yuque",
    inputSchema=YuqueGetUserInput.model_json_schema(),
)


async def handle_yuque_get_user(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_get_user tool call.

    Args:
        client: Yuque API client
        args: Tool arguments (empty)

    Returns:
        Formatted user data as text content
    """
    user = await client.get_user()
    return [TextContent(type="text", text=format_user(user))]


__all__ = [
    "yuque_get_user",
    "handle_yuque_get_user",
]
