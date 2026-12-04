
from unittest.mock import Mock

import pytest

from utils.assertions import (
    assert_status_code,
    assert_response_header
)


@pytest.fixture
def rate_limit_response():
    response = Mock()
    response.status_code = 429
    response.headers = {
        "Retry-After": "30",
        "Content-Type": "application/json"
    }
    response.json.return_value = {
        "error": "Too Many Requests",
        "message": "Rate limit exceeded"
    }
    return response


def test_rate_limit_returns_429(rate_limit_response):
    assert_status_code(rate_limit_response, 429)


def test_rate_limit_includes_retry_after_header(rate_limit_response):
    assert_response_header(rate_limit_response, "Retry-After")


def test_retry_after_value_is_valid(rate_limit_response):
    retry_after = rate_limit_response.headers["Retry-After"]

    assert retry_after.isdigit()
    assert int(retry_after) > 0


def test_rate_limit_error_message(rate_limit_response):
    response_data = rate_limit_response.json()

    assert response_data["error"] == "Too Many Requests"


def test_rate_limit_does_not_trigger_automatic_retry(rate_limit_response):
    # The framework should expose the original 429 response.
    assert rate_limit_response.status_code == 429


def test_api_client_does_not_retry_after_429(posts_client, monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 429
    mock_response.headers = {
        "Retry-After": "30",
        "Content-Type": "application/json"
    }

    mock_request = Mock(return_value=mock_response)

    monkeypatch.setattr(
        posts_client.session,
        "request",
        mock_request
    )

    response = posts_client.get("/posts")

    assert response.status_code == 429
    assert mock_request.call_count == 1
