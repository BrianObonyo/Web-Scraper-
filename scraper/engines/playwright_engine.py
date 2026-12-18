from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

from scraper.engines.base import BaseEngine


class PlaywrightEngine(BaseEngine):
    """Fetch rendered page HTML using Playwright."""

    def __init__(self, headless: bool = True, timeout: int = 30_000):
        if timeout <= 0:
            raise ValueError("Playwright timeout must be greater than zero.")

        self._playwright = None
        self._browser = None
        self._context = None
        self._page = None

        try:
            self._playwright = sync_playwright().start()
            self._browser = self._playwright.chromium.launch(headless=headless)
            self._context = self._browser.new_context(
                viewport={"width": 1440, "height": 1000},
            )
            self._page = self._context.new_page()
            self._page.set_default_timeout(timeout)
        except Exception as exc:
            self.close()
            raise RuntimeError(
                "Unable to start Playwright Chromium. "
                "Run 'playwright install chromium' and try again."
            ) from exc

    def fetch_page(self, url: str) -> str:
        parsed_url = urlparse(url.strip())
        if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
            raise ValueError("URL must be a valid http:// or https:// address.")
        if self._page is None:
            raise RuntimeError("Playwright browser is not initialized.")

        try:
            response = self._page.goto(url.strip(), wait_until="domcontentloaded")
            if response is not None and response.status >= 400:
                raise RuntimeError(
                    f"Request failed with HTTP status {response.status}: {url}"
                )
            return self._page.content()
        except RuntimeError:
            raise
        except Exception as exc:
            raise RuntimeError(f"Unable to load page: {url}") from exc

    def close(self) -> None:
        if getattr(self, "_page", None):
            close_page = getattr(self._page, "close", None)
            if close_page:
                close_page()
            self._page = None
        if getattr(self, "_context", None):
            close_context = getattr(self._context, "close", None)
            if close_context:
                close_context()
            self._context = None
        if getattr(self, "_browser", None):
            close_browser = getattr(self._browser, "close", None)
            if close_browser:
                close_browser()
            self._browser = None
        if getattr(self, "_playwright", None):
            stop_playwright = getattr(self._playwright, "stop", None)
            if stop_playwright:
                stop_playwright()
            self._playwright = None
