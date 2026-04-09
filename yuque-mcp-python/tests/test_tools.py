"""Tests for tool handlers."""

import pytest

from server import YuqueMCPServer
from tools import ALL_TOOLS, TOOL_HANDLERS


def test_all_tools_registered():
    """Test that all tools are registered."""
    assert len(ALL_TOOLS) == 16

    tool_names = [tool.name for tool in ALL_TOOLS]
    expected_tools = [
        "yuque_get_user",
        "yuque_search",
        "yuque_list_books",
        "yuque_get_book",
        "yuque_create_book",
        "yuque_update_book",
        "yuque_list_docs",
        "yuque_get_doc",
        "yuque_create_doc",
        "yuque_update_doc",
        "yuque_get_toc",
        "yuque_update_toc",
        "yuque_list_notes",
        "yuque_get_note",
        "yuque_create_note",
        "yuque_update_note",
    ]

    assert sorted(tool_names) == sorted(expected_tools)


def test_tool_handlers_registered():
    """Test that all tool handlers are registered."""
    assert len(TOOL_HANDLERS) == 16

    for tool in ALL_TOOLS:
        assert tool.name in TOOL_HANDLERS
        assert callable(TOOL_HANDLERS[tool.name])


def test_tool_schemas():
    """Test that all tools have valid input schemas."""
    for tool in ALL_TOOLS:
        assert tool.inputSchema is not None
        assert "type" in tool.inputSchema
        assert tool.inputSchema["type"] == "object"
        assert "properties" in tool.inputSchema


@pytest.mark.asyncio
async def test_server_initialization(yuque_token):
    """Test server initialization."""
    server = YuqueMCPServer(token=yuque_token)
    assert server.token == yuque_token

    # Get the underlying MCP server
    mcp_server = server.get_server()
    assert mcp_server is not None

    await server.close()


@pytest.mark.asyncio
async def test_server_list_tools(yuque_token):
    """Test server list_tools handler."""
    server = YuqueMCPServer(token=yuque_token)
    mcp_server = server.get_server()

    # Get the list_tools handler
    list_tools_func = None
    for decorator in mcp_server.list_tools._handlers:
        list_tools_func = decorator.func
        break

    assert list_tools_func is not None

    result = await list_tools_func()
    assert len(result.tools) == 16

    await server.close()
