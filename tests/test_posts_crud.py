
from utils.assertions import (
    assert_status_code,
    assert_json_content_type,
    assert_json_field
)

from test_data.posts_data import (
    UPDATED_POST_PAYLOAD,
    PARTIAL_POST_PAYLOAD
)


def test_update_post_with_put(posts_client):
    response = posts_client.update_post(
        1,
        UPDATED_POST_PAYLOAD
    )

    assert_status_code(response, 200)
    assert_json_content_type(response)

    updated_post = response.json()

    assert_json_field(
        updated_post,
        "title",
        UPDATED_POST_PAYLOAD["title"]
    )

    assert_json_field(
        updated_post,
        "body",
        UPDATED_POST_PAYLOAD["body"]
    )


def test_update_post_with_patch(posts_client):
    response = posts_client.patch_post(
        1,
        PARTIAL_POST_PAYLOAD
    )

    assert_status_code(response, 200)
    assert_json_content_type(response)

    updated_post = response.json()

    assert_json_field(
        updated_post,
        "title",
        PARTIAL_POST_PAYLOAD["title"]
    )


def test_delete_post(posts_client):
    response = posts_client.delete_post(1)

    assert_status_code(response, 200)
