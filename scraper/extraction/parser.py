from bs4 import BeautifulSoup


def extract_page_data(html: str, url: str) -> dict:
    """Extract basic page metadata and visible text from HTML."""
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    description_tag = soup.find("meta", attrs={"name": "description"})
    description = description_tag.get("content", "").strip() if description_tag else ""

    for element in soup(["script", "style", "noscript"]):
        element.decompose()

    text = soup.get_text(" ", strip=True)

    links = []
    for anchor in soup.find_all("a", href=True):
        links.append({
            "text": anchor.get_text(" ", strip=True),
            "href": anchor["href"]
        })

    return {
        "url": url,
        "title": title,
        "description": description,
        "text": text,
        "links": links,
    }
