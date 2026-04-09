"""Test configuration and fixtures."""

import asyncio

import pytest
import respx


@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests."""
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def yuque_token():
    """Yuque API token for testing."""
    return "test_token_12345678"


@pytest.fixture
def mock_yuque_api():
    """Mock Yuque API responses."""
    with respx.mock:
        yield respx


@pytest.fixture
def mock_user_response():
    """Mock user response."""
    return {
        "data": {
            "id": 123456,
            "type": "User",
            "login": "testuser",
            "name": "Test User",
            "description": "A test user",
            "avatar_url": "https://example.com/avatar.png",
            "created_at": "2020-01-01T00:00:00.000Z",
            "updated_at": "2020-01-01T00:00:00.000Z",
            "organizations": [],
            "pinned_repos": [],
        }
    }


@pytest.fixture
def mock_book_response():
    """Mock book/repository response."""
    return {
        "data": {
            "id": 789012,
            "type": "Book",
            "slug": "test-book",
            "name": "Test Book",
            "user_id": 123456,
            "user_login": "testuser",
            "user_name": "Test User",
            "description": "A test book",
            "visibility": "public",
            "public": 1,
            "pinned": 0,
            "comment_status": "open",
            "created_at": "2020-01-01T00:00:00.000Z",
            "updated_at": "2020-01-01T00:00:00.000Z",
            "namespace": "testuser/test-book",
            "avatar_url": "https://example.com/book-cover.png",
        }
    }


@pytest.fixture
def mock_doc_response():
    """Mock document response."""
    return {
        "data": {
            "id": 345678,
            "type": "Doc",
            "title": "Test Document",
            "slug": "test-document",
            "word_count": 100,
            "created_at": "2020-01-01T00:00:00.000Z",
            "updated_at": "2020-01-01T00:00:00.000Z",
            "content_updated_at": "2020-01-01T00:00:00.000Z",
            "created_by": "testuser",
            "updated_by": "testuser",
            "format": "markdown",
            "editor": "markdown",
            "body": "# Test Document\n\nThis is a test.",
            "body_draft": "",
            "body_lake": "",
            "published_at": "2020-01-01T00:00:00.000Z",
            "published_by": "testuser",
            "view_count": 10,
            "like_count": 5,
            "comment_count": 2,
            "summary": "A test document",
            "description": "A test document",
            "cover": "",
            "custom_description": "",
        }
    }
