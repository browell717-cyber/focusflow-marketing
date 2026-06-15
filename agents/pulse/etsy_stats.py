"""
Etsy stats fetcher for PULSE.
Pulls daily shop stats: orders, revenue, views, visits, conversion rate.
"""

import requests
from shared.config import ETSY_API_KEY, ETSY_SHOP_ID
from shared.logger import get_logger

log = get_logger("PULSE.etsy")

ETSY_BASE = "https://openapi.etsy.com/v3/application"


def get_etsy_stats(date: str) -> dict:
    """
    Get shop stats for a given date (YYYY-MM-DD).
    Returns orders, revenue, views, visits, conversion_rate.
    """
    headers = {"x-api-key": ETSY_API_KEY()}
    shop_id = ETSY_SHOP_ID()

    # ── Shop receipts (orders + revenue) ──────────────────
    receipts_resp = requests.get(
        f"{ETSY_BASE}/shops/{shop_id}/receipts",
        headers=headers,
        params={
            "min_created": _to_unix(date),
            "max_created": _to_unix(date, end_of_day=True),
            "limit": 100,
        },
        timeout=10
    )
    receipts_resp.raise_for_status()
    receipts = receipts_resp.json().get("results", [])

    orders = len(receipts)
    revenue = sum(
        r.get("grandtotal", {}).get("amount", 0) / 100
        for r in receipts
    )

    # ── Shop stats (views + visits) ────────────────────────
    stats_resp = requests.get(
        f"{ETSY_BASE}/shops/{shop_id}/stats",
        headers=headers,
        params={"unit": "day", "limit": 1},
        timeout=10
    )
    # Stats endpoint may not always be available; degrade gracefully
    views = 0
    visits = 0
    if stats_resp.status_code == 200:
        stats = stats_resp.json().get("results", [{}])[0]
        views = stats.get("views", 0)
        visits = stats.get("visits", 0)

    conversion_rate = (orders / visits * 100) if visits > 0 else 0

    log.debug(f"Etsy stats {date}: orders={orders}, revenue=${revenue:.2f}, "
              f"views={views}, visits={visits}, cvr={conversion_rate:.1f}%")

    return {
        "date": date,
        "orders": orders,
        "revenue": revenue,
        "views": views,
        "visits": visits,
        "conversion_rate": round(conversion_rate, 2),
    }


def _to_unix(date_str: str, end_of_day: bool = False) -> int:
    """Convert YYYY-MM-DD to Unix timestamp."""
    from datetime import datetime
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    if end_of_day:
        dt = dt.replace(hour=23, minute=59, second=59)
    return int(dt.timestamp())
