
from unittest.mock import Mock

import pytest

from test_data.posts_data import (
    INVALID_POST_PAYLOAD,
    EMPTY_POST_PAYLOAD
)


@pytest.mark.parametrize(
    "payload, expected_status",
    [
        (EMPTY_POST_PAYLOAD, 400),
        (INVALID_POST_PAYLOAD, 422),
        ({"title": "Only title"}, 400)
    ],
    ids=[
        "empty-payload",
        "invalid-data-types",
        "missing-required-fields"
    ]
)
def test_create_post_with_invalid_payload(
    posts_client,
    monkeypatch,
    payload,
    expected_status
):
    # Simulate validation errors returned by an API server.
    mock_response = Mock()
    mock_response.status_code = expected_status
    mock_response.json.return_value = {
        "error": "Validation failed"
    }

    mock_request = Mock(return_value=mock_response)

    monkeypatch.setattr(
        posts_client.session,
        "request",
        mock_request
    )

    response = posts_client.create_post(payload)

    assert response.status_code == expected_status

    # Verify that the client sends the supplied payload.
    request_payload = mock_request.call_args.kwargs["json"]
    assert request_payload == payload

    assert mock_request.call_count == 1
