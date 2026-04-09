# Yuque MCP Server (Python)

A Python implementation of the Yuque MCP Server that exposes the Yuque (语雀) API as MCP (Model Context Protocol) tools. This is the official-quality Python MCP server for Yuque.

## Features

- **16 MCP Tools**: Complete coverage of Yuque API including User, Search, Books, Docs, TOC, and Notes
- **Dual Transport Support**: Both stdio and streamable-http (SSE) transports
- **Type-Safe**: Built with Pydantic for robust parameter validation
- **Async/Await**: Full async support with httpx
- **AI-Friendly**: Optimized response formatting to reduce token usage

## Installation

```bash
pip install -e .
```

Or for development with testing dependencies:

```bash
pip install -e ".[dev]"
```

## Configuration

Set your Yuque personal access token:

```bash
export YUQUE_PERSONAL_TOKEN="your_token_here"
```

Or pass it via the CLI argument:

```bash
yuque-mcp --token your_token_here
```

## Usage

### Stdio Transport (Default)

```bash
export YUQUE_PERSONAL_TOKEN="your_token"
yuque-mcp
```

### HTTP Transport (Streamable-HTTP)

```bash
export YUQUE_PERSONAL_TOKEN="your_token"
export PORT=3000
python -m YuqueMCP.http_server
```

The HTTP server will run on `http://localhost:3000` (or the port specified in PORT env var).

## Available Tools

### User
- `yuque_get_user` - Get current authenticated user information

### Search
- `yuque_search` - Search across books, docs, and notes

### Books (知识库)
- `yuque_list_books` - List all books for a user
- `yuque_get_book` - Get a book by ID or namespace
- `yuque_create_book` - Create a new book
- `yuque_update_book` - Update an existing book

### Docs
- `yuque_list_docs` - List documents in a book
- `yuque_get_doc` - Get a document by ID
- `yuque_create_doc` - Create a new document
- `yuque_update_doc` - Update an existing document

### TOC
- `yuque_get_toc` - Get table of contents for a book
- `yuque_update_toc` - Update table of contents for a book

### Notes (小记)
- `yuque_list_notes` - List notes
- `yuque_get_note` - Get a note by ID
- `yuque_create_note` - Create a new note
- `yuque_update_note` - Update an existing note

## Development

### Code Quality

```bash
ruff check src/
ruff format src/
```

### Testing

```bash
pytest
```

### Running Development Server

```bash
# Stdio mode
python -m YuqueMCP

# HTTP mode
python -m YuqueMCP.http_server
```

## Architecture

```
src/
├── server.py              # MCP Server core (tool registration)
├── main.py                # CLI entry (stdio transport)
├── http_server.py         # HTTP entry (streamable-http transport)
├── tools/                 # Tool implementations
│   ├── user.py            # User tools
│   ├── book.py            # Book/知识库 tools
│   ├── doc.py             # Document tools
│   ├── toc.py             # TOC tools
│   ├── search.py          # Search tool
│   └── note.py            # Note/小记 tools
├── services/
│   ├── yuque_client.py    # Yuque API HTTP client
│   └── models.py          # Pydantic models for API types
└── utils/
    └── format.py           # Data formatting utilities
```

## Yuque API

- Base URL: https://www.yuque.com/api/v2
- Authentication: X-Auth-Token header
- Documentation: https://app.swaggerhub.com/apiproxy/registry/Jeff-Tian/yuque-open_api/2.0.1

## License

MIT
