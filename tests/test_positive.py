
from utils.assertions import (
    assert_status_code,
    assert_json_field,
    assert_json_content_type,
    assert_response_header
)


def test_get_all_posts(posts_client):
    response = posts_client.get_all_posts()

    assert_status_code(response, 200)
    assert_json_content_type(response)

    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0


def test_get_single_post(posts_client):
    response = posts_client.get_post(1)

    assert_status_code(response, 200)
    assert_json_content_type(response)

    post = response.json()

    assert_json_field(post, "id", 1)
    assert isinstance(post["title"], str)
    assert isinstance(post["body"], str)


def test_create_post(posts_client):
    from test_data.posts_data import VALID_POST_PAYLOAD

    response = posts_client.create_post(VALID_POST_PAYLOAD)

    assert_status_code(response, 201)
    assert_json_content_type(response)

    created_post = response.json()
    assert_json_field(created_post, "title", VALID_POST_PAYLOAD["title"])
    assert_json_field(created_post, "userId", VALID_POST_PAYLOAD["userId"])
    assert_response_header(response, "Content-Type")
