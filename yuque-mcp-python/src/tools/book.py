"""Book (知识库) tool implementations."""

from typing import Any

from mcp.server.models import Tool, TextContent
from pydantic import BaseModel

from ..services import YuqueClient
from ..utils.format import format_repo


class YuqueListBooksInput(BaseModel):
    """Input for yuque_list_books tool."""

    login: str
    type: str = "all"


yuque_list_books = Tool(
    name="yuque_list_books",
    description="List all books (知识库) for a user",
    inputSchema=YuqueListBooksInput.model_json_schema(),
)


class YuqueGetBookInput(BaseModel):
    """Input for yuque_get_book tool."""

    id_or_namespace: str


yuque_get_book = Tool(
    name="yuque_get_book",
    description="Get a book by ID or namespace (user_login/book_slug)",
    inputSchema=YuqueGetBookInput.model_json_schema(),
)


class YuqueCreateBookInput(BaseModel):
    """Input for yuque_create_book tool."""

    login: str
    name: str
    slug: str
    description: str | None = None
    public: int = 1


yuque_create_book = Tool(
    name="yuque_create_book",
    description="Create a new book (知识库)",
    inputSchema=YuqueCreateBookInput.model_json_schema(),
)


class YuqueUpdateBookInput(BaseModel):
    """Input for yuque_update_book tool."""

    id: int
    name: str | None = None
    slug: str | None = None
    description: str | None = None
    public: int | None = None
    logo: str | None = None


yuque_update_book = Tool(
    name="yuque_update_book",
    description="Update an existing book (知识库)",
    inputSchema=YuqueUpdateBookInput.model_json_schema(),
)


async def handle_yuque_list_books(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_list_books tool call."""
    input_data = YuqueListBooksInput(**args)
    repos = await client.list_user_repos(
        login=input_data.login,
        type=input_data.type,
    )

    import json

    formatted = [format_repo(repo) for repo in repos]
    return [TextContent(type="text", text=json.dumps(formatted, ensure_ascii=False, indent=2))]


async def handle_yuque_get_book(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_get_book tool call."""
    input_data = YuqueGetBookInput(**args)
    repo = await client.get_repo(id_or_namespace=input_data.id_or_namespace)
    return [TextContent(type="text", text=format_repo(repo))]


async def handle_yuque_create_book(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_create_book tool call."""
    from ..services import CreateBookRequest

    input_data = YuqueCreateBookInput(**args)
    request = CreateBookRequest(
        name=input_data.name,
        slug=input_data.slug,
        description=input_data.description,
        public=input_data.public,
    )
    repo = await client.create_user_repo(login=input_data.login, request=request)
    return [TextContent(type="text", text=format_repo(repo))]


async def handle_yuque_update_book(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_update_book tool call."""
    from ..services import UpdateBookRequest

    input_data = YuqueUpdateBookInput(**args)
    request = UpdateBookRequest(
        name=input_data.name,
        slug=input_data.slug,
        description=input_data.description,
        public=input_data.public,
        logo=input_data.logo,
    )
    repo = await client.update_repo(id=input_data.id, request=request)
    return [TextContent(type="text", text=format_repo(repo))]


__all__ = [
    "yuque_list_books",
    "yuque_get_book",
    "yuque_create_book",
    "yuque_update_book",
    "handle_yuque_list_books",
    "handle_yuque_get_book",
    "handle_yuque_create_book",
    "handle_yuque_update_book",
]
