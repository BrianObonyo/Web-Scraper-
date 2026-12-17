from playwright.sync_api import sync_playwright

from scraper.engines.base import BaseEngine


class PlaywrightEngine(BaseEngine):
    """Fetch rendered page HTML using Playwright."""

    def __init__(self, headless: bool = True, timeout: int = 30_000):
        self._playwright = sync_playwright().start()
        self._browser = self._playwright.chromium.launch(headless=headless)
        self._page = self._browser.new_page()
        self._page.set_default_timeout(timeout)

    def fetch_page(self, url: str) -> str:
        response = self._page.goto(url, wait_until="domcontentloaded")
        if response is not None and response.status >= 400:
            raise RuntimeError(f"Request failed with HTTP status {response.status}: {url}")
        return self._page.content()

    def close(self) -> None:
        if getattr(self, "_browser", None):
            self._browser.close()
            self._browser = None
        if getattr(self, "_playwright", None):
            self._playwright.stop()
            self._playwright = None
