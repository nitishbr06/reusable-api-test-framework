
import pytest
import requests

from utils.assertions import (
    assert_status_code,
    assert_json_field,
    assert_response_header,
    assert_json_content_type
)


@pytest.fixture
def sample_response():
    response = requests.Response()
    response.status_code = 200
    response.headers["Content-Type"] = "application/json; charset=utf-8"
    response.headers["X-Test-Header"] = "test-value"
    response._content = b'{"id": 1, "title": "Test Post"}'
    return response


def test_assert_status_code(sample_response):
    assert_status_code(sample_response, 200)


def test_assert_json_field():
    response_data = {"id": 1, "title": "Test Post"}
    assert_json_field(response_data, "id", 1)


def test_assert_response_header(sample_response):
    assert_response_header(sample_response, "X-Test-Header")


def test_assert_json_content_type(sample_response):
    assert_json_content_type(sample_response)


def test_assert_status_code_detects_failure(sample_response):
    with pytest.raises(AssertionError):
        assert_status_code(sample_response, 201)


def test_assert_json_field_detects_failure():
    with pytest.raises(AssertionError):
        assert_json_field({"id": 1}, "id", 2)
