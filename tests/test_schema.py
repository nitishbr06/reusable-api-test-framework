
import pytest
from jsonschema.exceptions import ValidationError

from utils.schema_validator import validate_response


VALID_POST_RESPONSE = {
    "userId": 1,
    "id": 1,
    "title": "Test post",
    "body": "Test post body"
}


def test_valid_post_response_schema():
    validate_response(VALID_POST_RESPONSE, "post_schema.json")


@pytest.mark.parametrize(
    "invalid_response",
    [
        {
            "id": 1,
            "title": "Missing userId",
            "body": "Test body"
        },
        {
            "userId": 1,
            "id": "invalid",
            "title": "Invalid ID type",
            "body": "Test body"
        },
        {
            "userId": 1,
            "id": 1,
            "title": 123,
            "body": "Invalid title type"
        }
    ]
)
def test_invalid_post_response_schema(invalid_response):
    with pytest.raises(ValidationError):
        validate_response(invalid_response, "post_schema.json")


def test_actual_api_post_response_schema(posts_client):
    response = posts_client.get_post(1)

    assert response.status_code == 200

    validate_response(response.json(), "post_schema.json")
