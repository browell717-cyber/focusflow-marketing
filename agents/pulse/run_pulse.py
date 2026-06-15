"""
PULSE — FocusFlow Analytics Agent
====================================
Runs daily at 7 AM CT.
Pulls Etsy shop stats + Meta Ads metrics.
Emails Ben a digest and updates master-experiments-db.md.

Usage:
  python run_pulse.py              # Live run
  python run_pulse.py --dry-run    # Print digest without emailing
"""

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.pulse.etsy_stats import get_etsy_stats
from agents.pulse.meta_stats import get_meta_stats
from agents.pulse.digest_builder import build_digest
from agents.pulse.experiments_updater import update_experiments_db
from shared.logger import get_logger
from shared.notify import send_email

log = get_logger("PULSE")


def run(dry_run: bool = False):
    log.info(f"PULSE starting — dry_run={dry_run}")
    today = datetime.now().strftime("%Y-%m-%d")
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    # ── Etsy stats ─────────────────────────────────────────
    log.info("Fetching Etsy stats...")
    try:
        etsy = get_etsy_stats(date=yesterday)
        log.info(f"  ✓ Etsy: {etsy.get('orders', 0)} orders, ${etsy.get('revenue', 0):.2f} revenue")
    except Exception as e:
        log.error(f"  ✗ Etsy stats failed: {e}")
        etsy = {"error": str(e)}

    # ── Meta Ads stats ─────────────────────────────────────
    log.info("Fetching Meta Ads stats...")
    try:
        meta = get_meta_stats(date=yesterday)
        log.info(f"  ✓ Meta: ${meta.get('spend', 0):.2f} spend, {meta.get('clicks', 0)} clicks")
    except Exception as e:
        log.warning(f"  ✗ Meta stats skipped (no active ads or API issue): {e}")
        meta = {"error": str(e), "spend": 0, "clicks": 0, "impressions": 0, "roas": 0}

    # ── Build digest ───────────────────────────────────────
    digest_md, digest_html = build_digest(today, etsy, meta)

    if dry_run:
        log.info("DRY RUN — printing digest, not emailing or updating DB")
        print("\n" + "=" * 60)
        print(digest_md)
        print("=" * 60 + "\n")
        return

    # ── Email Ben ──────────────────────────────────────────
    send_email(
        subject=f"📊 PULSE Daily Digest — {today}",
        body_html=digest_html,
    )

    # ── Update experiments DB ──────────────────────────────
    try:
        update_experiments_db(today, etsy, meta)
        log.info("Experiments DB updated.")
    except Exception as e:
        log.error(f"Failed to update experiments DB: {e}")

    log.info("PULSE complete.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PULSE — FocusFlow Analytics Agent")
    parser.add_argument("--dry-run", action="store_true", help="Print digest, don't email or update DB")
    args = parser.parse_args()
    run(dry_run=args.dry_run)
