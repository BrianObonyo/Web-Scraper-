from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from scraper.engines.playwright_engine import PlaywrightEngine
from scraper.extraction.parser import extract_page_data
from scraper.processing.cleaner import clean_page_data
from scraper.config import get_bool, get_positive_int
from scraper.storage.exporter import export_json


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


def test_config_rejects_invalid_boolean(monkeypatch):
    monkeypatch.setenv("TEST_BOOLEAN", "sometimes")
    with pytest.raises(ValueError, match="TEST_BOOLEAN"):
        get_bool("TEST_BOOLEAN")


def test_config_rejects_invalid_positive_integer(monkeypatch):
    monkeypatch.setenv("TEST_TIMEOUT", "not-a-number")
    with pytest.raises(ValueError, match="positive integer"):
        get_positive_int("TEST_TIMEOUT", 30000)


def test_parser_rejects_non_string_html():
    with pytest.raises(TypeError, match="HTML content"):
        extract_page_data(None, "https://example.com")


def test_cleaner_handles_malformed_links_and_values():
    result = clean_page_data({
        "url": 42,
        "title": None,
        "description": "  Description ",
        "text": ["not", "text"],
        "links": [None, {}, {"href": ""}, {"href": "/valid"}],
    })

    assert result["url"] == ""
    assert result["title"] == ""
    assert result["text"] == ""
    assert result["links"] == [{"href": "/valid"}]


def test_export_json_rejects_invalid_data():
    with pytest.raises(TypeError, match="dictionary"):
        export_json(["not", "a", "dictionary"])
