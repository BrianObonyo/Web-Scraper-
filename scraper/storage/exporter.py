import json
from pathlib import Path

import pandas as pd


def export_json(data: dict, output_path: str = "output/scraped_data.json") -> Path:
    if not isinstance(data, dict):
        raise TypeError("Export data must be a dictionary.")

    path = Path(output_path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    except (OSError, TypeError, ValueError) as exc:
        raise RuntimeError(f"Unable to write JSON export to {path}: {exc}") from exc
    return path


def export_csv(data: dict, output_path: str = "output/scraped_data.csv") -> Path:
    """Export page metadata and text; links are serialized as JSON in one cell."""
    if not isinstance(data, dict):
        raise TypeError("Export data must be a dictionary.")

    path = Path(output_path)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        row = {
            "url": data.get("url", ""),
            "title": data.get("title", ""),
            "description": data.get("description", ""),
            "text": data.get("text", ""),
            "links": json.dumps(data.get("links", []), ensure_ascii=False),
        }
        pd.DataFrame([row]).to_csv(path, index=False)
    except (OSError, TypeError, ValueError) as exc:
        raise RuntimeError(f"Unable to write CSV export to {path}: {exc}") from exc
    return path
