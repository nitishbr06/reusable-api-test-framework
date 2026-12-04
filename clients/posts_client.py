
from clients.base_client import BaseAPIClient


class PostsAPIClient(BaseAPIClient):
    """
    API client for JSONPlaceholder Posts endpoints.
    """

    ENDPOINT = "/posts"

    def get_all_posts(self):
        return self.get(self.ENDPOINT)

    def get_post(self, post_id: int):
        return self.get(f"{self.ENDPOINT}/{post_id}")

    def create_post(self, payload: dict):
        return self.post(
            self.ENDPOINT,
            json=payload
        )

    def update_post(self, post_id: int, payload: dict):
        return self.put(
            f"{self.ENDPOINT}/{post_id}",
            json=payload
        )

    def patch_post(self, post_id: int, payload: dict):
        return self.patch(
            f"{self.ENDPOINT}/{post_id}",
            json=payload
        )

    def delete_post(self, post_id: int):
        return self.delete(f"{self.ENDPOINT}/{post_id}")
