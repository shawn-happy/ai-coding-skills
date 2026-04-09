"""Yuque API HTTP client using httpx."""

import asyncio
from typing import Any

import httpx

from .models import (
    Book,
    CreateBookRequest,
    CreateDocRequest,
    CreateNoteRequest,
    Doc,
    DocSummary,
    Note,
    Repo,
    SearchItem,
    SearchRequest,
    TocItem,
    UpdateBookRequest,
    UpdateDocRequest,
    UpdateNoteRequest,
    UpdateTocRequest,
    User,
)


class YuqueClientError(Exception):
    """Custom exception for Yuque API errors."""

    def __init__(self, message: str, status_code: int | None = None, response_data: Any = None):
        self.message = message
        self.status_code = status_code
        self.response_data = response_data
        super().__init__(self.message)


class YuqueClient:
    """Async HTTP client for Yuque API."""

    BASE_URL = "https://www.yuque.com/api/v2"

    def __init__(self, token: str, timeout: float = 30.0):
        """Initialize the Yuque client.

        Args:
            token: Yuque personal access token
            timeout: Request timeout in seconds
        """
        self.token = token
        self.timeout = timeout
        self._client: httpx.AsyncClient | None = None

    async def __aenter__(self) -> "YuqueClient":
        """Async context manager entry."""
        await self.ensure_client()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        """Async context manager exit."""
        await self.close()

    async def ensure_client(self) -> None:
        """Ensure the HTTP client is initialized."""
        if self._client is None:
            self._client = httpx.AsyncClient(
                base_url=self.BASE_URL,
                timeout=self.timeout,
                headers={
                    "X-Auth-Token": self.token,
                    "User-Agent": "YuqueMCP/0.1.0",
                },
            )

    async def close(self) -> None:
        """Close the HTTP client."""
        if self._client:
            await self._client.aclose()
            self._client = None

    async def _request(
        self,
        method: str,
        path: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """Make an authenticated request to the Yuque API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            path: API endpoint path
            **kwargs: Additional arguments for httpx.request

        Returns:
            Response data as dictionary

        Raises:
            YuqueClientError: If the request fails
        """
        await self.ensure_client()

        response = await self._client.request(method, path, **kwargs)

        if response.is_error:
            error_msg = response.text
            try:
                error_data = response.json()
                if "message" in error_data:
                    error_msg = error_data["message"]
            except Exception:
                pass
            raise YuqueClientError(
                f"Yuque API error ({response.status_code}): {error_msg}",
                status_code=response.status_code,
                response_data=response.text,
            )

        return response.json()

    async def get_user(self) -> User:
        """Get current authenticated user information.

        Returns:
            User object with user information
        """
        data = await self._request("GET", "/user")
        return User.model_validate(data["data"])

    async def search(self, q: str, type: str = "doc", limit: int = 20) -> list[SearchItem]:
        """Search across books, docs, and notes.

        Args:
            q: Search query
            type: Search type (doc, repo, etc.)
            limit: Maximum number of results

        Returns:
            List of search result items
        """
        data = await self._request(
            "GET",
            "/search",
            params={"q": q, "type": type, "limit": limit},
        )
        return [SearchItem.model_validate(item) for item in data.get("data", [])]

    async def list_user_repos(self, login: str, type: str = "all") -> list[Repo]:
        """List all repositories/books for a user.

        Args:
            login: User login name
            type: Repo type filter (all, Book, etc.)

        Returns:
            List of repository objects
        """
        data = await self._request("GET", f"/users/{login}/repos", params={"type": type})
        return [Repo.model_validate(repo) for repo in data.get("data", [])]

    async def get_repo(self, id_or_namespace: int | str) -> Repo:
        """Get a repository/book by ID or namespace.

        Args:
            id_or_namespace: Repository ID or namespace (user_login/book_slug)

        Returns:
            Repository object
        """
        data = await self._request("GET", f"/repos/{id_or_namespace}")
        return Repo.model_validate(data["data"])

    async def create_user_repo(self, login: str, request: CreateBookRequest) -> Repo:
        """Create a new repository/book for a user.

        Args:
            login: User login name
            request: Create book request data

        Returns:
            Created repository object
        """
        data = await self._request(
            "POST",
            f"/users/{login}/repos",
            json=request.model_dump(exclude_none=True),
        )
        return Repo.model_validate(data["data"])

    async def update_repo(self, id: int, request: UpdateBookRequest) -> Repo:
        """Update a repository/book.

        Args:
            id: Repository ID
            request: Update book request data

        Returns:
            Updated repository object
        """
        data = await self._request(
            "PUT",
            f"/repos/{id}",
            json=request.model_dump(exclude_none=True),
        )
        return Repo.model_validate(data["data"])

    async def list_docs(self, repo_id: int) -> list[DocSummary]:
        """List documents in a repository.

        Args:
            repo_id: Repository ID

        Returns:
            List of document summary objects
        """
        data = await self._request("GET", f"/repos/{repo_id}/docs")
        return [DocSummary.model_validate(doc) for doc in data.get("data", [])]

    async def get_doc(self, repo_id: int, doc_id: int) -> Doc:
        """Get a document by ID.

        Args:
            repo_id: Repository ID
            doc_id: Document ID

        Returns:
            Document object with body content
        """
        data = await self._request("GET", f"/repos/{repo_id}/docs/{doc_id}")
        return Doc.model_validate(data["data"])

    async def create_doc(self, repo_id: int, request: CreateDocRequest) -> Doc:
        """Create a new document in a repository.

        Args:
            repo_id: Repository ID
            request: Create document request data

        Returns:
            Created document object
        """
        data = await self._request(
            "POST",
            f"/repos/{repo_id}/docs",
            json=request.model_dump(exclude_none=True),
        )
        return Doc.model_validate(data["data"])

    async def update_doc(self, repo_id: int, doc_id: int, request: UpdateDocRequest) -> Doc:
        """Update a document.

        Args:
            repo_id: Repository ID
            doc_id: Document ID
            request: Update document request data

        Returns:
            Updated document object
        """
        data = await self._request(
            "PUT",
            f"/repos/{repo_id}/docs/{doc_id}",
            json=request.model_dump(exclude_none=True),
        )
        return Doc.model_validate(data["data"])

    async def get_toc(self, repo_id: int) -> list[TocItem]:
        """Get table of contents for a repository.

        Args:
            repo_id: Repository ID

        Returns:
            List of TOC items
        """
        data = await self._request("GET", f"/repos/{repo_id}/toc")
        return [TocItem.model_validate(item) for item in data.get("data", [])]

    async def update_toc(self, repo_id: int, request: UpdateTocRequest) -> list[TocItem]:
        """Update table of contents for a repository.

        Args:
            repo_id: Repository ID
            request: Update TOC request data

        Returns:
            Updated list of TOC items
        """
        data = await self._request(
            "PUT",
            f"/repos/{repo_id}/toc",
            json=request.model_dump(exclude_none=True),
        )
        return [TocItem.model_validate(item) for item in data.get("data", [])]

    async def list_notes(self, limit: int = 20) -> list[Note]:
        """List notes.

        Args:
            limit: Maximum number of notes to return

        Returns:
            List of note objects
        """
        data = await self._request("GET", "/notes", params={"limit": limit})
        return [Note.model_validate(note) for note in data.get("data", [])]

    async def get_note(self, note_id: int) -> Note:
        """Get a note by ID.

        Args:
            note_id: Note ID

        Returns:
            Note object
        """
        data = await self._request("GET", f"/notes/{note_id}")
        return Note.model_validate(data["data"])

    async def create_note(self, request: CreateNoteRequest) -> Note:
        """Create a new note.

        Args:
            request: Create note request data

        Returns:
            Created note object
        """
        data = await self._request(
            "POST",
            "/notes",
            json=request.model_dump(exclude_none=True),
        )
        return Note.model_validate(data["data"])

    async def update_note(self, note_id: int, request: UpdateNoteRequest) -> Note:
        """Update a note.

        Args:
            note_id: Note ID
            request: Update note request data

        Returns:
            Updated note object
        """
        data = await self._request(
            "PUT",
            f"/notes/{note_id}",
            json=request.model_dump(exclude_none=True),
        )
        return Note.model_validate(data["data"])
