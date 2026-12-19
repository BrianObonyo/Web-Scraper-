from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

from scraper.engines.base import BaseEngine


class SeleniumEngine(BaseEngine):
    """Fetch rendered page HTML using Selenium and Chrome."""

    def __init__(self, headless: bool = True, timeout: int = 30):
        if timeout <= 0:
            raise ValueError("Selenium timeout must be greater than zero.")

        options = Options()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--window-size=1440,1000")
        self._driver = webdriver.Chrome(options=options)
        self._timeout = timeout
        self._driver.set_page_load_timeout(timeout)

    def fetch_page(self, url: str) -> str:
        self._driver.get(url)
        WebDriverWait(self._driver, self._timeout).until(
            lambda driver: driver.execute_script("return document.readyState") == "complete"
        )
        return self._driver.page_source

    def close(self) -> None:
        if getattr(self, "_driver", None):
            self._driver.quit()
            self._driver = None
