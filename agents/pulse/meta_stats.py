"""
Meta Ads stats fetcher for PULSE.
Pulls daily campaign performance: spend, impressions, clicks, ROAS.
Requires Meta Business Suite + Ad Account set up for FocusFlow.
"""

import requests
from shared.config import META_ACCESS_TOKEN, META_AD_ACCOUNT_ID
from shared.logger import get_logger

log = get_logger("PULSE.meta")

GRAPH_BASE = "https://graph.facebook.com/v19.0"


def get_meta_stats(date: str) -> dict:
    """
    Get Meta Ads performance for a given date (YYYY-MM-DD).
    Returns spend, impressions, clicks, ctr, cpc, roas, conversions.
    """
    ad_account = META_AD_ACCOUNT_ID()
    token = META_ACCESS_TOKEN()

    params = {
        "access_token": token,
        "time_range": f'{{"since":"{date}","until":"{date}"}}',
        "fields": (
            "spend,impressions,clicks,ctr,cpc,"
            "actions,action_values,cost_per_action_type"
        ),
        "level": "account",
    }

    resp = requests.get(
        f"{GRAPH_BASE}/{ad_account}/insights",
        params=params,
        timeout=15
    )
    resp.raise_for_status()
    data = resp.json().get("data", [])

    if not data:
        log.info(f"No Meta Ads data for {date} — no active campaigns or no spend")
        return {
            "date": date,
            "spend": 0.0,
            "impressions": 0,
            "clicks": 0,
            "ctr": 0.0,
            "cpc": 0.0,
            "roas": 0.0,
            "purchases": 0,
        }

    row = data[0]
    spend = float(row.get("spend", 0))
    impressions = int(row.get("impressions", 0))
    clicks = int(row.get("clicks", 0))
    ctr = float(row.get("ctr", 0))
    cpc = float(row.get("cpc", 0))

    # Extract purchases and purchase value from actions
    actions = row.get("actions", [])
    action_values = row.get("action_values", [])

    purchases = next(
        (int(a["value"]) for a in actions if a["action_type"] == "purchase"), 0
    )
    purchase_value = next(
        (float(v["value"]) for v in action_values if v["action_type"] == "purchase"), 0.0
    )
    roas = purchase_value / spend if spend > 0 else 0.0

    log.debug(f"Meta stats {date}: spend=${spend:.2f}, clicks={clicks}, "
              f"purchases={purchases}, ROAS={roas:.2f}x")

    return {
        "date": date,
        "spend": spend,
        "impressions": impressions,
        "clicks": clicks,
        "ctr": round(ctr, 2),
        "cpc": round(cpc, 2),
        "roas": round(roas, 2),
        "purchases": purchases,
        "purchase_value": purchase_value,
    }
