
from config.settings import settings


class TokenManager:
    """
    Manages API authentication tokens.

    Reads tokens from environment-based settings.
    Does not generate, refresh, or expose secrets in logs.
    """

    def __init__(self, token: str | None = None):
        self._token = token if token is not None else settings.api_token

    def get_access_token(self) -> str | None:
        return self._token

    def has_token(self) -> bool:
        return bool(self._token)

    def get_auth_headers(self) -> dict[str, str]:
        if not self._token:
            return {}

        return {
            "Authorization": f"Bearer {self._token}"
        }
