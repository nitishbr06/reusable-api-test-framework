
import os
from dataclasses import dataclass

from dotenv import load_dotenv

from config.environments import ENVIRONMENTS


load_dotenv()


def get_bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)

    if value is None:
        return default

    return value.strip().lower() in ("true", "1", "yes")


@dataclass(frozen=True)
class Settings:
    environment: str
    base_url: str
    timeout: float
    api_token: str | None
    verify_ssl: bool
    log_level: str


def load_settings() -> Settings:
    environment = os.getenv("API_ENV", "dev").lower()

    if environment not in ENVIRONMENTS:
        raise ValueError(
            f"Unknown environment: {environment}. "
            f"Available environments: {list(ENVIRONMENTS.keys())}"
        )

    base_url = (
        os.getenv("API_BASE_URL")
        or ENVIRONMENTS[environment]["base_url"]
    ).rstrip("/")

    timeout = float(os.getenv("API_TIMEOUT", "10"))

    if timeout <= 0:
        raise ValueError("API_TIMEOUT must be greater than zero")

    return Settings(
        environment=environment,
        base_url=base_url,
        timeout=timeout,
        api_token=os.getenv("API_TOKEN") or None,
        verify_ssl=get_bool_env("API_VERIFY_SSL", True),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper()
    )


settings = load_settings()
