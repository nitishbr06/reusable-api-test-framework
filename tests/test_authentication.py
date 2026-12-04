
from unittest.mock import Mock

import pytest

from clients.auth_client import AuthAPIClient


@pytest.fixture
def auth_client():
    return AuthAPIClient()


def test_authentication_with_valid_token(auth_client, monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "access_token": "mock-valid-token"
    }

    monkeypatch.setattr(
        auth_client,
        "post",
        lambda *args, **kwargs: mock_response
    )

    response = auth_client.authenticate({
        "username": "testuser",
        "password": "testpassword"
    })

    assert response.status_code == 200
    assert response.json()["access_token"] == "mock-valid-token"


def test_authentication_with_invalid_credentials(auth_client, monkeypatch):
    mock_response = Mock()
    mock_response.status_code = 401

    monkeypatch.setattr(
        auth_client,
        "post",
        lambda *args, **kwargs: mock_response
    )

    response = auth_client.authenticate({
        "username": "invalid",
        "password": "invalid"
    })

    assert response.status_code == 401
