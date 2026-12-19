import os

from dotenv import load_dotenv

load_dotenv()


def get_bool(name: str, default: bool = True) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ValueError(
        f"{name} must be one of: true, false, 1, 0, yes, no, on, off"
    )


def get_positive_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        result = int(value.strip())
    except (AttributeError, ValueError) as exc:
        raise ValueError(f"{name} must be a positive integer.") from exc
    if result <= 0:
        raise ValueError(f"{name} must be a positive integer.")
    return result


SCRAPER_ENGINE = os.getenv("SCRAPER_ENGINE", "playwright").strip().lower()
if SCRAPER_ENGINE not in {"playwright", "selenium"}:
    raise ValueError(
        "SCRAPER_ENGINE must be 'playwright' or 'selenium'. "
        f"Received: {SCRAPER_ENGINE!r}"
    )
HEADLESS = get_bool("HEADLESS", True)
PAGE_TIMEOUT = get_positive_int("PAGE_TIMEOUT", 30000)
TARGET_URL = os.getenv("TARGET_URL", "https://example.com").strip()
