import argparse
import sys
from urllib.parse import urlparse

from scraper.config import HEADLESS, PAGE_TIMEOUT, SCRAPER_ENGINE, TARGET_URL
from scraper.engines.playwright_engine import PlaywrightEngine
from scraper.engines.selenium_engine import SeleniumEngine
from scraper.extraction.parser import extract_page_data
from scraper.processing.cleaner import clean_page_data
from scraper.storage.exporter import export_csv, export_json


def create_engine(name: str):
    if not name:
        raise ValueError("Browser engine name cannot be empty.")
    if name == "playwright":
        return PlaywrightEngine(headless=HEADLESS, timeout=PAGE_TIMEOUT)
    if name == "selenium":
        return SeleniumEngine(
            headless=HEADLESS,
            timeout=max(1, PAGE_TIMEOUT // 1000),
        )
    raise ValueError("Unsupported engine. Choose 'playwright' or 'selenium'.")


def is_valid_http_url(url: str) -> bool:
    if not isinstance(url, str):
        return False
    parsed = urlparse(url.strip())
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def main():
    parser = argparse.ArgumentParser(description="Extract page content using a browser automation engine.")
    parser.add_argument("--url", default=TARGET_URL, help="Website URL to scrape")
    parser.add_argument(
        "--engine",
        choices=("playwright", "selenium"),
        default=SCRAPER_ENGINE,
        help="Browser automation engine",
    )
    parser.add_argument("--format", choices=("json", "csv", "both"), default="both")
    args = parser.parse_args()

    if not is_valid_http_url(args.url):
        parser.error("URL must be a valid http:// or https:// address.")

    try:
        with create_engine(args.engine) as engine:
            html = engine.fetch_page(args.url)

        data = clean_page_data(extract_page_data(html, args.url))

        if args.format in ("json", "both"):
            print(f"Saved: {export_json(data)}")
        if args.format in ("csv", "both"):
            print(f"Saved: {export_csv(data)}")
        print(f"Extracted page: {data['title'] or args.url}")

    except Exception as exc:
        print(f"Scraping failed: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
