"""
Pinterest research module for SCOUT.
Uses Pinterest API v5 to find trending pins and top keywords per niche.
"""

import requests
from shared.config import PINTEREST_ACCESS_TOKEN
from shared.logger import get_logger

log = get_logger("SCOUT.pinterest")

PINTEREST_BASE = "https://api.pinterest.com/v5"


def search_pinterest_trends(keyword: str, limit: int = 10) -> list[dict]:
    """
    Search Pinterest for pins matching a keyword.
    Returns list of dicts with pin title, description, save count, link.
    """
    headers = {"Authorization": f"Bearer {PINTEREST_ACCESS_TOKEN()}"}
    params = {
        "query": keyword,
        "page_size": limit,
        "bookmark": None,
    }
    # Remove None values
    params = {k: v for k, v in params.items() if v is not None}

    resp = requests.get(
        f"{PINTEREST_BASE}/search/pins",
        headers=headers,
        params=params,
        timeout=10
    )
    resp.raise_for_status()
    data = resp.json()

    results = []
    for pin in data.get("items", []):
        media = pin.get("media", {})
        results.append({
            "title": pin.get("title", ""),
            "description": pin.get("description", "")[:200],
            "save_count": pin.get("save_count", 0),
            "link": pin.get("link", ""),
            "image_url": media.get("images", {}).get("600x", {}).get("url", ""),
        })

    log.debug(f"Pinterest '{keyword}': {len(results)} pins")
    return results
