"""
Etsy research module for SCOUT.
Uses Etsy Open API v3 to pull top listings for a keyword.
Returns pricing, views, and favorite counts for competitive analysis.
"""

import requests
from shared.config import ETSY_API_KEY
from shared.logger import get_logger

log = get_logger("SCOUT.etsy")

ETSY_BASE = "https://openapi.etsy.com/v3/application"


def search_etsy_trending(keyword: str, limit: int = 10) -> list[dict]:
    """
    Search Etsy for top listings matching a keyword.
    Returns list of dicts with title, price, views, favorites, url.
    """
    headers = {"x-api-key": ETSY_API_KEY()}
    params = {
        "keywords": keyword,
        "limit": limit,
        "sort_on": "score",           # Etsy relevance score
        "taxonomy_id": 2078,          # Digital downloads category
        "is_digital": "true",
    }

    resp = requests.get(
        f"{ETSY_BASE}/listings/active",
        headers=headers,
        params=params,
        timeout=10
    )
    resp.raise_for_status()
    data = resp.json()

    results = []
    for item in data.get("results", []):
        results.append({
            "title": item.get("title", ""),
            "price": item.get("price", {}).get("amount", 0) / 100,
            "currency": item.get("price", {}).get("currency_code", "USD"),
            "views": item.get("views", 0),
            "favorites": item.get("num_favorers", 0),
            "url": f"https://www.etsy.com/listing/{item.get('listing_id', '')}",
            "tags": item.get("tags", []),
        })

    log.debug(f"Etsy '{keyword}': {len(results)} results")
    return results
