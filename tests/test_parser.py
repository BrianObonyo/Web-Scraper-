from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from scraper.engines.playwright_engine import PlaywrightEngine
from scraper.extraction.parser import extract_page_data
from scraper.processing.cleaner import clean_page_data


def test_extract_page_data():
    html = """
    <html>
      <head>
        <title>Example Page</title>
        <meta name="description" content="A test page">
      </head>
      <body>
        <h1>Hello</h1>
        <a href="/about">About</a>
        <script>var ignored = true;</script>
      </body>
    </html>
    """
    result = extract_page_data(html, "https://example.com")

    assert result["title"] == "Example Page"
    assert result["description"] == "A test page"
    assert "Hello" in result["text"]
    assert result["links"] == [{"text": "About", "href": "/about"}]


def test_clean_page_data_normalizes_whitespace():
    result = clean_page_data({
        "url": "https://example.com",
        "title": "  Example   Page ",
        "description": " A   description ",
        "text": " Some   page  text ",
        "links": [{"text": "", "href": "/about"}, {"text": "Empty", "href": ""}],
    })

    assert result["title"] == "Example Page"
    assert result["description"] == "A description"
    assert result["text"] == "Some page text"
    assert len(result["links"]) == 1


def test_playwright_rejects_invalid_url(monkeypatch):
    monkeypatch.setattr(
        "scraper.engines.playwright_engine.sync_playwright",
        lambda: SimpleNamespace(
            start=lambda: SimpleNamespace(
                chromium=SimpleNamespace(
                    launch=lambda **kwargs: SimpleNamespace(
                        new_context=lambda **kwargs: SimpleNamespace(
                            new_page=lambda: Mock(
                                set_default_timeout=Mock(),
                            )
                        )
                    )
                ),
                stop=Mock(),
            )
        ),
    )

    engine = PlaywrightEngine()
    with pytest.raises(ValueError, match="valid http"):
        engine.fetch_page("not-a-url")
    engine.close()


def test_playwright_fetches_rendered_html(monkeypatch):
    page = Mock()
    page.goto.return_value = SimpleNamespace(status=200)
    page.content.return_value = "<html><title>Rendered</title></html>"

    context = SimpleNamespace(new_page=lambda: page)
    browser = SimpleNamespace(
        new_context=lambda **kwargs: context,
        close=Mock(),
    )
    playwright = SimpleNamespace(
        chromium=SimpleNamespace(launch=lambda **kwargs: browser),
        stop=Mock(),
    )
    monkeypatch.setattr(
        "scraper.engines.playwright_engine.sync_playwright",
        lambda: SimpleNamespace(start=lambda: playwright),
    )

    engine = PlaywrightEngine(headless=False, timeout=12_000)
    assert engine.fetch_page("https://example.com") == (
        "<html><title>Rendered</title></html>"
    )

    page.set_default_timeout.assert_called_once_with(12_000)
    page.goto.assert_called_once_with(
        "https://example.com",
        wait_until="domcontentloaded",
    )
    engine.close()
