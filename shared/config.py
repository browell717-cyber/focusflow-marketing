"""
Shared config loader for all FocusFlow marketing agents.
Reads credentials from .env file. Raises clear errors if anything is missing.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env from repo root (two levels up from shared/)
_env_path = Path(__file__).parent.parent / ".env"
load_dotenv(_env_path)


def require(key: str) -> str:
    """Get a required env var. Raises ValueError with clear message if missing."""
    val = os.getenv(key)
    if not val:
        raise ValueError(
            f"Missing required credential: {key}\n"
            f"Add it to .env (see .env.example for instructions)"
        )
    return val


def get(key: str, default: str = "") -> str:
    """Get an optional env var with a default."""
    return os.getenv(key, default)


# ─── Etsy ────────────────────────────────────────────────
ETSY_API_KEY   = lambda: require("ETSY_API_KEY")
ETSY_SHOP_ID   = lambda: require("ETSY_SHOP_ID")

# ─── Meta ────────────────────────────────────────────────
META_APP_ID              = lambda: require("META_APP_ID")
META_APP_SECRET          = lambda: require("META_APP_SECRET")
META_ACCESS_TOKEN        = lambda: require("META_ACCESS_TOKEN")
META_AD_ACCOUNT_ID       = lambda: require("META_AD_ACCOUNT_ID")
META_PAGE_ID             = lambda: require("META_PAGE_ID")
META_INSTAGRAM_ACCOUNT_ID = lambda: require("META_INSTAGRAM_ACCOUNT_ID")

# ─── Canva ───────────────────────────────────────────────
CANVA_ACCESS_TOKEN = lambda: require("CANVA_ACCESS_TOKEN")
CANVA_CLIENT_ID    = lambda: require("CANVA_CLIENT_ID")

# ─── Pinterest ────────────────────────────────────────────
PINTEREST_ACCESS_TOKEN = lambda: require("PINTEREST_ACCESS_TOKEN")

# ─── SerpAPI ─────────────────────────────────────────────
SERPAPI_KEY = lambda: require("SERPAPI_KEY")

# ─── Outlook ─────────────────────────────────────────────
OUTLOOK_CLIENT_ID     = lambda: require("OUTLOOK_CLIENT_ID")
OUTLOOK_CLIENT_SECRET = lambda: require("OUTLOOK_CLIENT_SECRET")
OUTLOOK_TENANT_ID     = lambda: require("OUTLOOK_TENANT_ID")
NOTIFICATION_EMAIL    = lambda: get("NOTIFICATION_EMAIL", "ben@benfranklinplumbingnwa.com")

# ─── Paths ────────────────────────────────────────────────
SKILL_ARCHIVE_PATH  = get("SKILL_ARCHIVE_PATH", "../etsy-ai/skill-archive")
EXPERIMENTS_DB_PATH = get("EXPERIMENTS_DB_PATH", "../etsy-ai/skill-archive/master-experiments-db.md")
