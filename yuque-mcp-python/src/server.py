"""MCP Server core implementation for Yuque API."""

import asyncio
import logging
from typing import Any

from mcp.server import Server
from mcp.server.models import JSONRPCMessage
from mcp.types import (
    ListResourcesResponse,
    ListToolsResponse,
    Tool as MCPTool,
)
from pydantic import ValidationError

from .services import YuqueClient, YuqueClientError
from .tools import ALL_TOOLS, TOOL_HANDLERS

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("yuque_mcp")


class YuqueMCPServer:
    """Yuque MCP Server implementation."""

    def __init__(self, token: str):
        """Initialize the Yuque MCP server.

        Args:
            token: Yuque personal access token
        """
        self.server = Server("yuque-mcp")
        self.token = token
        self._client: YuqueClient | None = None

        self._setup_handlers()

    async def get_client(self) -> YuqueClient:
        """Get or create Yuque API client.

        Returns:
            YuqueClient instance
        """
        if self._client is None:
            self._client = YuqueClient(token=self.token)
            await self._client.ensure_client()
        return self._client

    async def close(self) -> None:
        """Close the server and cleanup resources."""
        if self._client:
            await self._client.close()
            self._client = None

    def _setup_handlers(self) -> None:
        """Setup MCP server handlers."""

        @self.server.list_resources()
        async def list_resources() -> ListResourcesResponse:
            """List available resources.

            Yuque MCP server doesn't expose resources, only tools.
            """
            return ListResourcesResponse(resources=[])

        @self.server.list_tools()
        async def list_tools() -> ListToolsResponse:
            """List available tools."""
            return ListToolsResponse(tools=[MCPTool(**t.model_dump()) for t in ALL_TOOLS])

        @self.server.call_tool()
        async def call_tool(name: str, arguments: Any) -> list[dict[str, Any]]:
            """Handle tool calls.

            Args:
                name: Tool name
                arguments: Tool arguments

            Returns:
                Tool result as list of text content items

            Raises:
                ValueError: If tool is not found
                ValidationError: If arguments are invalid
                YuqueClientError: If API call fails
            """
            logger.info(f"Tool called: {name}")

            if name not in TOOL_HANDLERS:
                raise ValueError(f"Unknown tool: {name}")

            handler = TOOL_HANDLERS[name]
            client = await self.get_client()

            try:
                result = await handler(client, arguments if arguments else {})

                # Convert TextContent objects to dict format
                return [{"type": r.type, "text": r.text} for r in result]
            except YuqueClientError as e:
                logger.error(f"Yuque API error: {e}")
                return [
                    {
                        "type": "text",
                        "text": f"Error: {e.message}",
                    }
                ]
            except ValidationError as e:
                logger.error(f"Validation error: {e}")
                return [
                    {
                        "type": "text",
                        "text": f"Validation error: {str(e)}",
                    }
                ]
            except Exception as e:
                logger.exception(f"Unexpected error: {e}")
                return [
                    {
                        "type": "text",
                        "text": f"Unexpected error: {str(e)}",
                    }
                ]

    def get_server(self) -> Server:
        """Get the underlying MCP Server instance.

        Returns:
            Server instance
        """
        return self.server


def create_server(token: str) -> YuqueMCPServer:
    """Factory function to create a Yuque MCP server.

    Args:
        token: Yuque personal access token

    Returns:
        YuqueMCPServer instance
    """
    return YuqueMCPServer(token=token)
