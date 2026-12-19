from bs4 import BeautifulSoup


def extract_page_data(html: str, url: str) -> dict:
    """Extract basic page metadata and visible text from HTML."""
    if not isinstance(html, str):
        raise TypeError("HTML content must be a string.")
    if not isinstance(url, str):
        raise TypeError("Page URL must be a string.")

    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    description_tag = soup.find("meta", attrs={"name": "description"})
    description_value = description_tag.get("content", "") if description_tag else ""
    description = (
        description_value.strip()
        if isinstance(description_value, str)
        else ""
    )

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
