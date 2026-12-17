def clean_page_data(data: dict) -> dict:
    """Normalize extracted text and remove empty link entries."""
    cleaned = dict(data)
    cleaned["title"] = " ".join(cleaned.get("title", "").split())
    cleaned["description"] = " ".join(cleaned.get("description", "").split())
    cleaned["text"] = " ".join(cleaned.get("text", "").split())
    cleaned["links"] = [
        link for link in cleaned.get("links", [])
        if link.get("href")
    ]
    return cleaned
