"""Note (小记) tool implementations."""

from typing import Any

from mcp.server.models import Tool, TextContent
from pydantic import BaseModel

from ..services import CreateNoteRequest, UpdateNoteRequest, YuqueClient
from ..utils.format import format_note


class YuqueListNotesInput(BaseModel):
    """Input for yuque_list_notes tool."""

    limit: int = 20


yuque_list_notes = Tool(
    name="yuque_list_notes",
    description="List notes (小记)",
    inputSchema=YuqueListNotesInput.model_json_schema(),
)


class YuqueGetNoteInput(BaseModel):
    """Input for yuque_get_note tool."""

    id: int


yuque_get_note = Tool(
    name="yuque_get_note",
    description="Get a note by ID",
    inputSchema=YuqueGetNoteInput.model_json_schema(),
)


class YuqueCreateNoteInput(BaseModel):
    """Input for yuque_create_note tool."""

    title: str
    body: str
    format: str = "markdown"


yuque_create_note = Tool(
    name="yuque_create_note",
    description="Create a new note (小记)",
    inputSchema=YuqueCreateNoteInput.model_json_schema(),
)


class YuqueUpdateNoteInput(BaseModel):
    """Input for yuque_update_note tool."""

    id: int
    title: str | None = None
    body: str | None = None
    format: str | None = None
    published: bool | None = None


yuque_update_note = Tool(
    name="yuque_update_note",
    description="Update an existing note (小记)",
    inputSchema=YuqueUpdateNoteInput.model_json_schema(),
)


async def handle_yuque_list_notes(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_list_notes tool call."""
    import json

    input_data = YuqueListNotesInput(**args)
    notes = await client.list_notes(limit=input_data.limit)
    formatted = [format_note(note) for note in notes]
    return [TextContent(type="text", text=json.dumps(formatted, ensure_ascii=False, indent=2))]


async def handle_yuque_get_note(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_get_note tool call."""
    input_data = YuqueGetNoteInput(**args)
    note = await client.get_note(note_id=input_data.id)
    return [TextContent(type="text", text=format_note(note))]


async def handle_yuque_create_note(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_create_note tool call."""
    input_data = YuqueCreateNoteInput(**args)
    request = CreateNoteRequest(
        title=input_data.title,
        body=input_data.body,
        format=input_data.format,
    )
    note = await client.create_note(request=request)
    return [TextContent(type="text", text=format_note(note))]


async def handle_yuque_update_note(client: YuqueClient, args: dict[str, Any]) -> list[TextContent]:
    """Handle yuque_update_note tool call."""
    input_data = YuqueUpdateNoteInput(**args)
    request = UpdateNoteRequest(
        title=input_data.title,
        body=input_data.body,
        format=input_data.format,
        published=input_data.published,
    )
    note = await client.update_note(note_id=input_data.id, request=request)
    return [TextContent(type="text", text=format_note(note))]


__all__ = [
    "yuque_list_notes",
    "yuque_get_note",
    "yuque_create_note",
    "yuque_update_note",
    "handle_yuque_list_notes",
    "handle_yuque_get_note",
    "handle_yuque_create_note",
    "handle_yuque_update_note",
]
