def clean_page_data(data: dict) -> dict:
    """Normalize extracted text and remove empty link entries."""
    if not isinstance(data, dict):
        raise TypeError("Page data must be a dictionary.")

    cleaned = dict(data)
    for field in ("title", "description", "text", "url"):
        value = cleaned.get(field, "")
        cleaned[field] = " ".join(value.split()) if isinstance(value, str) else ""

    links = cleaned.get("links", [])
    if not isinstance(links, list):
        links = []
    cleaned["links"] = [
        dict(link)
        for link in links
        if isinstance(link, dict) and isinstance(link.get("href"), str)
        and link["href"].strip()
    ]
    return cleaned
