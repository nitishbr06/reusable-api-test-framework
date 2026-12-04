
import pytest

from clients.posts_client import PostsAPIClient
from utils.token_manager import TokenManager


@pytest.fixture
def posts_client():
    """
    Provides a fresh PostsAPIClient for each test.

    Automatically closes the HTTP session after execution.
    """

    client = PostsAPIClient()

    yield client

    client.close()


@pytest.fixture
def token_manager():
    """
    Provides reusable token management.
    """

    return TokenManager()


@pytest.fixture
def auth_headers(token_manager):
    """
    Provides authentication headers when a token exists.

    Returns an empty dictionary for unauthenticated requests.
    """

    return token_manager.get_auth_headers()
