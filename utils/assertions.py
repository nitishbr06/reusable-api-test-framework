
from typing import Any

import requests


def assert_status_code(
    response: requests.Response,
    expected_status: int
) -> None:
    """Validate the HTTP response status code."""
    assert response.status_code == expected_status, (
        f"Expected HTTP {expected_status}, "
        f"but received HTTP {response.status_code}. "
        f"Response: {response.text[:500]}"
    )


def assert_json_field(
    response_data: dict,
    field: str,
    expected_value: Any
) -> None:
    """Validate that a JSON field exists and has the expected value."""
    assert field in response_data, (
        f"Expected field '{field}' was missing from the response"
    )
    assert response_data[field] == expected_value, (
        f"Expected '{field}' to be {expected_value!r}, "
        f"but received {response_data[field]!r}"
    )


def assert_response_header(
    response: requests.Response,
    header: str
) -> None:
    """Validate that a response header exists."""
    assert header in response.headers, (
        f"Expected response header '{header}' was missing"
    )


def assert_json_content_type(response: requests.Response) -> None:
    """Validate that the response Content-Type indicates JSON."""
    content_type = response.headers.get("Content-Type", "")
    assert "application/json" in content_type.lower(), (
        f"Expected JSON Content-Type, received '{content_type}'"
    )
