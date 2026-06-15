"""
SCOUT — FocusFlow Market Research Agent
========================================
Runs every Monday at 6 AM CT.
Searches for trending keywords, top Etsy competitors, and Pinterest niches.
Outputs a Markdown report to the skill-archive folder.

Usage:
  python run_scout.py              # Live run
  python run_scout.py --dry-run    # Print report without saving
"""

import argparse
import sys
from datetime import datetime
from pathlib import Path

# Add repo root to path so shared/ imports work
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.scout.etsy_research import search_etsy_trending
from agents.scout.pinterest_research import search_pinterest_trends
from agents.scout.google_trends import search_google_trends
from agents.scout.report_builder import build_report
from shared.config import SKILL_ARCHIVE_PATH
from shared.logger import get_logger
from shared.notify import send_email

log = get_logger("SCOUT")

NICHES = [
    "ADHD planner",
    "budget tracker",
    "habit tracker",
    "meal planner printable",
    "content creator template",
    "wellness journal",
    "neurodivergent planner",
    "digital download planner",
]


def run(dry_run: bool = False):
    log.info(f"SCOUT starting — dry_run={dry_run}")
    week = datetime.now().strftime("%Y-W%U")

    research = {}

    # ── Etsy trending ─────────────────────────────────────
    log.info("Fetching Etsy trends...")
    for niche in NICHES:
        try:
            research[niche] = {"etsy": search_etsy_trending(niche)}
            log.info(f"  ✓ Etsy: {niche}")
        except Exception as e:
            log.warning(f"  ✗ Etsy failed for '{niche}': {e}")
            research[niche] = {"etsy": None}

    # ── Pinterest trending ─────────────────────────────────
    log.info("Fetching Pinterest trends...")
    for niche in NICHES:
        try:
            research[niche]["pinterest"] = search_pinterest_trends(niche)
            log.info(f"  ✓ Pinterest: {niche}")
        except Exception as e:
            log.warning(f"  ✗ Pinterest failed for '{niche}': {e}")
            research[niche]["pinterest"] = None

    # ── Google Trends ──────────────────────────────────────
    log.info("Fetching Google Trends...")
    for niche in NICHES:
        try:
            research[niche]["google"] = search_google_trends(niche)
            log.info(f"  ✓ Google: {niche}")
        except Exception as e:
            log.warning(f"  ✗ Google Trends failed for '{niche}': {e}")
            research[niche]["google"] = None

    # ── Build report ───────────────────────────────────────
    report_md = build_report(week, research)

    if dry_run:
        log.info("DRY RUN — printing report, not saving")
        print("\n" + "=" * 60)
        print(report_md)
        print("=" * 60 + "\n")
        return

    # ── Save report ────────────────────────────────────────
    archive_path = Path(SKILL_ARCHIVE_PATH)
    archive_path.mkdir(parents=True, exist_ok=True)
    report_file = archive_path / f"scout-report-{week}.md"
    report_file.write_text(report_md)
    log.info(f"Report saved: {report_file}")

    # ── Email Ben ──────────────────────────────────────────
    html_body = f"<pre>{report_md}</pre>"
    send_email(
        subject=f"⚡ SCOUT Report — Week {week}",
        body_html=html_body,
    )

    log.info("SCOUT complete.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SCOUT — FocusFlow Market Research Agent")
    parser.add_argument("--dry-run", action="store_true", help="Print report, don't save or email")
    args = parser.parse_args()
    run(dry_run=args.dry_run)
