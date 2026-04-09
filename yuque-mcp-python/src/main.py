"""CLI entry point for Yuque MCP Server using stdio transport."""

import argparse
import asyncio
import os
import sys

from mcp.server.stdio import stdio_server

from .yuque_mcp import __version__
from .server import create_server


def parse_args() -> argparse.Namespace:
    """Parse command line arguments.

    Returns:
        Parsed arguments
    """
    parser = argparse.ArgumentParser(
        prog="yuque-mcp",
        description="Yuque MCP Server - A Model Context Protocol server for Yuque API",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="Show version and exit",
    )
    parser.add_argument(
        "--token",
        type=str,
        default=None,
        help="Yuque personal access token (overrides YUQUE_PERSONAL_TOKEN env var)",
    )
    return parser.parse_args()


def get_token(args: argparse.Namespace) -> str:
    """Get Yuque API token from args or environment.

    Args:
        args: Parsed command line arguments

    Returns:
        Yuque API token

    Raises:
        ValueError: If token is not provided
    """
    if args.token:
        return args.token

    token = os.environ.get("YUQUE_PERSONAL_TOKEN")
    if not token:
        raise ValueError(
            "Yuque API token is required. Provide it via --token argument "
            "or YUQUE_PERSONAL_TOKEN environment variable."
        )
    return token


async def run() -> None:
    """Run the MCP server with stdio transport."""
    args = parse_args()

    if args.version:
        print(f"yuque-mcp {__version__}")
        sys.exit(0)

    token = get_token(args)

    # Create server instance
    server_wrapper = create_server(token)
    server = server_wrapper.get_server()

    # Run with stdio transport
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )

    # Cleanup
    await server_wrapper.close()


def main() -> None:
    """Main entry point."""
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
