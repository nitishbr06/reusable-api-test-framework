
from utils.assertions import assert_status_code


def test_get_first_post(posts_client):
    response = posts_client.get_post(1)

    assert_status_code(response, 200)
    assert response.json()["id"] == 1


def test_get_last_post(posts_client):
    response = posts_client.get_post(100)

    assert_status_code(response, 200)
    assert response.json()["id"] == 100


def test_get_post_above_maximum_id(posts_client):
    response = posts_client.get_post(101)

    assert_status_code(response, 404)
