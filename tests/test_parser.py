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
