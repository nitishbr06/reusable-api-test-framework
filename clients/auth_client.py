
from clients.base_client import BaseAPIClient


class AuthAPIClient(BaseAPIClient):
    """
    Reusable client for authentication and protected API requests.
    """

    def authenticate(self, credentials: dict):
        """Submit credentials to an authentication endpoint."""
        return self.post("/auth/login", json=credentials)

    def access_protected_resource(self, endpoint: str, token: str | None = None):
        """
        Access a protected resource using an optional bearer token.
        """
        headers = {}

        if token:
            headers["Authorization"] = f"Bearer {token}"

        return self.get(endpoint, headers=headers)
