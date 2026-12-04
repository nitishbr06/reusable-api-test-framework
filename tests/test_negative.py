
from utils.assertions import assert_status_code


def test_get_nonexistent_post(posts_client):
    response = posts_client.get_post(999999)

    assert_status_code(response, 404)


def test_get_post_with_invalid_id(posts_client):
    response = posts_client.get("/posts/invalid")

    assert_status_code(response, 404)


def test_get_post_with_negative_id(posts_client):
    response = posts_client.get_post(-1)

    assert_status_code(response, 404)
