
from unittest.mock import Mock

import pytest

from clients.auth_client import AuthAPIClient


@pytest.fixture
def auth_client():
    client = AuthAPIClient()
    yield client
    client.close()


def test_authorized_user_can_access_resource(
    auth_client, monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 200

    mock_request = Mock(return_value=mock_response)

    monkeypatch.setattr(
        auth_client.session,
        "request",
        mock_request
    )

    response = auth_client.access_protected_resource(
        "/posts/1",
        token="valid-test-token"
    )

    assert response.status_code == 200

    request_headers = mock_request.call_args.kwargs["headers"]
    assert request_headers["Authorization"] == "Bearer valid-test-token"


def test_unauthorized_user_cannot_access_resource(
    auth_client, monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 403

    monkeypatch.setattr(
        auth_client.session,
        "request",
        Mock(return_value=mock_response)
    )

    response = auth_client.access_protected_resource(
        "/posts/1",
        token="insufficient-permission-token"
    )

    assert response.status_code == 403


def test_unauthenticated_user_cannot_access_resource(
    auth_client, monkeypatch
):
    mock_response = Mock()
    mock_response.status_code = 401

    mock_request = Mock(return_value=mock_response)

    monkeypatch.setattr(
        auth_client.session,
        "request",
        mock_request
    )

    response = auth_client.access_protected_resource("/posts/1")

    assert response.status_code == 401

    request_headers = mock_request.call_args.kwargs["headers"]
    assert "Authorization" not in request_headers
