import os

from dotenv import load_dotenv

load_dotenv()


def get_bool(name: str, default: bool = True) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


SCRAPER_ENGINE = os.getenv("SCRAPER_ENGINE", "playwright").strip().lower()
HEADLESS = get_bool("HEADLESS", True)
PAGE_TIMEOUT = int(os.getenv("PAGE_TIMEOUT", "30000"))
TARGET_URL = os.getenv("TARGET_URL", "https://example.com")
