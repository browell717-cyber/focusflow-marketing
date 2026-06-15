"""
Google Trends research module for SCOUT.
Uses SerpAPI to pull related queries and interest-over-time data.
"""

import requests
from shared.config import SERPAPI_KEY
from shared.logger import get_logger

log = get_logger("SCOUT.google")

SERPAPI_BASE = "https://serpapi.com/search.json"


def search_google_trends(keyword: str) -> dict:
    """
    Pull Google Trends data for a keyword.
    Returns interest score, rising queries, and top related queries.
    """
    params = {
        "engine": "google_trends",
        "q": keyword,
        "data_type": "RELATED_QUERIES",
        "api_key": SERPAPI_KEY(),
        "geo": "US",
        "date": "today 3-m",   # Last 3 months
    }

    resp = requests.get(SERPAPI_BASE, params=params, timeout=15)
    resp.raise_for_status()
    data = resp.json()

    trending = data.get("related_queries", {})
    rising = [q.get("query") for q in trending.get("rising", [])[:5]]
    top = [q.get("query") for q in trending.get("top", [])[:5]]

    log.debug(f"Google Trends '{keyword}': {len(rising)} rising, {len(top)} top")
    return {
        "keyword": keyword,
        "rising_queries": rising,
        "top_queries": top,
    }
