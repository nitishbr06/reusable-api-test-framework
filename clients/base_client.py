
import logging
from typing import Any

import requests

from config.settings import Settings, settings


logger = logging.getLogger(__name__)


class BaseAPIClient:
    """
    Reusable base client for sending HTTP requests.

    Responsibilities:
    - Base URL management
    - Request timeout
    - Common headers
    - Authentication headers
    - SSL verification
    - Request and response logging
    - Consistent HTTP request handling
    """

    def __init__(self, config: Settings = settings):
        self.config = config
        self.base_url = config.base_url.rstrip("/")
        self.timeout = config.timeout

        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "Reusable-API-Test-Framework/1.0"
        })

        if config.api_token:
            self.session.headers.update({
                "Authorization": f"Bearer {config.api_token}"
            })

    def request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any
    ) -> requests.Response:
        """
        Send an HTTP request and return the raw response.

        Does not automatically retry or raise for HTTP error
        status codes. This allows negative tests to inspect
        responses such as 400, 401, 403 and 429.
        """

        method = method.upper()

        url = f"{self.base_url}/{endpoint.lstrip('/')}"

        timeout = kwargs.pop("timeout", self.timeout)

        verify = kwargs.pop(
            "verify",
            self.config.verify_ssl
        )

        safe_endpoint = endpoint.split("?")[0]

        logger.info(
            "Sending %s request to %s",
            method,
            safe_endpoint
        )

        try:
            response = self.session.request(
                method=method,
                url=url,
                timeout=timeout,
                verify=verify,
                **kwargs
            )

            logger.info(
                "Received response: HTTP %s",
                response.status_code
            )

            return response

        except requests.RequestException:
            logger.exception(
                "HTTP request failed: %s %s",
                method,
                safe_endpoint
            )
            raise

    def get(self, endpoint: str, **kwargs: Any):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs: Any):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs: Any):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs: Any):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs: Any):
        return self.request("DELETE", endpoint, **kwargs)

    def close(self):
        self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
