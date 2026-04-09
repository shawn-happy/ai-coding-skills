"""Tests for Yuque API client."""

import pytest

from services import YuqueClient


@pytest.mark.asyncio
async def test_client_initialization(yuque_token):
    """Test client initialization."""
    client = YuqueClient(token=yuque_token)
    assert client.token == yuque_token
    assert client._client is None

    await client.close()


@pytest.mark.asyncio
async def test_client_context_manager(yuque_token):
    """Test client as async context manager."""
    async with YuqueClient(token=yuque_token) as client:
        assert client.token == yuque_token
        assert client._client is not None


@pytest.mark.asyncio
async def test_client_ensure_client(yuque_token):
    """Test client ensure_client method."""
    client = YuqueClient(token=yuque_token)
    assert client._client is None

    await client.ensure_client()
    assert client._client is not None

    await client.close()


@pytest.mark.asyncio
async def test_client_get_user(yuque_token, mock_yuque_api, mock_user_response):
    """Test getting user information."""
    from respx import Route

    # Mock the API response
    mock_yuque_api.get("https://www.yuque.com/api/v2/user").mock(
        return_value=mock_user_response
    )

    async with YuqueClient(token=yuque_token) as client:
        user = await client.get_user()

        assert user.id == 123456
        assert user.login == "testuser"
        assert user.name == "Test User"


@pytest.mark.asyncio
async def test_client_error_handling(yuque_token, mock_yuque_api):
    """Test API error handling."""
    from respx import Route
    from services import YuqueClientError

    # Mock an error response
    mock_yuque_api.get("https://www.yuque.com/api/v2/user").mock(
        return_value=404,
        json={"message": "Not found"},
    )

    async with YuqueClient(token=yuque_token) as client:
        with pytest.raises(YuqueClientError) as exc_info:
            await client.get_user()

        assert exc_info.value.status_code == 404
        assert "Not found" in exc_info.value.message
