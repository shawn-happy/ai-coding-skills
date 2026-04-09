"""HTTP server entry point for Yuque MCP Server using SSE transport."""

import asyncio
import os
import signal
from typing import Any

import uvicorn
from mcp.server.sse import SseServerTransport
from mcp.server.stdio import stdio_server
from mcp.types import InitializationOptions
from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Route

from .yuque_mcp import __version__
from .server import YuqueMCPServer, create_server


def get_token() -> str:
    """Get Yuque API token from environment.

    Returns:
        Yuque API token

    Raises:
        ValueError: If token is not provided
    """
    token = os.environ.get("YUQUE_PERSONAL_TOKEN")
    if not token:
        raise ValueError(
            "YUQUE_PERSONAL_TOKEN environment variable is required for HTTP server mode."
        )
    return token


def get_port() -> int:
    """Get server port from environment.

    Returns:
        Port number (default: 3000)
    """
    return int(os.environ.get("PORT", "3000"))


def get_host() -> str:
    """Get server host from environment.

    Returns:
        Host address (default: "0.0.0.0")
    """
    return os.environ.get("HOST", "0.0.0.0")


def create_app() -> tuple[Starlette, YuqueMCPServer]:
    """Create Starlette application with SSE transport.

    Returns:
        Tuple of (Starlette app, YuqueMCPServer instance)
    """
    token = get_token()
    server_wrapper = create_server(token)
    server = server_wrapper.get_server()

    # Create SSE transport
    sse_transport = SseServerTransport("/messages")

    # Create routes
    async def handle_sse(request: Request) -> Any:
        """Handle SSE connection."""
        async with sse_transport.connect_sse(
            request.scope, request.receive, request._send
        ) as streams:
            await server.run(
                streams[0],
                streams[1],
                InitializationOptions(
                    server_name="yuque-mcp",
                    server_version=__version__,
                ),
            )

    async def handle_messages(request: Request) -> Any:
        """Handle POST messages."""
        await sse_transport.handle_post_message(
            request.scope, request.receive, request._send
        )

    async def handle_health(request: Request) -> Any:
        """Health check endpoint."""
        from starlette.responses import JSONResponse

        return JSONResponse({"status": "healthy", "version": __version__})

    # Create Starlette app
    app = Starlette(
        debug=False,
        routes=[
            Route("/sse", endpoint=handle_sse),
            Route("/messages", endpoint=handle_messages, methods=["POST"]),
            Route("/health", endpoint=handle_health),
        ],
    )

    return app, server_wrapper


def shutdown_handler(signum: int, frame: Any) -> None:
    """Handle shutdown signals."""
    print("Shutting down server...")
    signal.raise_signal(signal.SIGTERM)


def main() -> None:
    """Main entry point for HTTP server."""
    print(f"Starting Yuque MCP Server v{__version__} in HTTP mode")

    # Setup signal handlers
    signal.signal(signal.SIGINT, shutdown_handler)
    signal.signal(signal.SIGTERM, shutdown_handler)

    # Create app
    app, _ = create_app()

    # Get server config from environment
    host = get_host()
    port = get_port()

    print(f"Server listening on http://{host}:{port}")
    print(f"  SSE endpoint: http://{host}:{port}/sse")
    print(f"  Messages endpoint: http://{host}:{port}/messages")
    print(f"  Health check: http://{host}:{port}/health")

    # Run with uvicorn
    try:
        uvicorn.run(app, host=host, port=port, log_level="info")
    except KeyboardInterrupt:
        print("\nServer stopped")


if __name__ == "__main__":
    main()
