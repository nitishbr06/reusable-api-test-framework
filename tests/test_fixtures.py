
def test_posts_client_fixture(posts_client):
    response = posts_client.get_post(1)

    assert response.status_code == 200
    assert response.json()["id"] == 1


def test_token_manager_fixture(token_manager):
    assert token_manager.has_token() is False


def test_auth_headers_fixture(auth_headers):
    assert isinstance(auth_headers, dict)
    assert "Authorization" not in auth_headers
