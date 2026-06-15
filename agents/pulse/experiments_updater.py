"""
Updates master-experiments-db.md with daily PULSE data.
Appends a new row to the Running Totals table.
"""

import re
from pathlib import Path
from datetime import datetime
from shared.config import EXPERIMENTS_DB_PATH
from shared.logger import get_logger

log = get_logger("PULSE.experiments")


def update_experiments_db(date: str, etsy: dict, meta: dict):
    """
    Append today's numbers to master-experiments-db.md Running Totals.
    Safe to call even if the file doesn't exist — will log a warning and skip.
    """
    db_path = Path(EXPERIMENTS_DB_PATH)
    if not db_path.exists():
        log.warning(f"Experiments DB not found at {db_path} — skipping update")
        return

    content = db_path.read_text()

    revenue = etsy.get("revenue", 0)
    spend = meta.get("spend", 0)
    net = revenue - spend

    # Append a daily log entry before the final note
    entry = (
        f"\n### Daily Log — {date}\n"
        f"- Etsy Revenue: ${revenue:.2f}\n"
        f"- Meta Spend: ${spend:.2f}\n"
        f"- Net: ${net:.2f}\n"
        f"- Etsy Orders: {etsy.get('orders', 0)}\n"
        f"- Conversion Rate: {etsy.get('conversion_rate', 0):.1f}%\n"
        f"- Meta ROAS: {meta.get('roas', 0):.2f}x\n"
    )

    # Insert before the final italic note at the bottom
    marker = "\n*Log every experiment"
    if marker in content:
        content = content.replace(marker, entry + marker)
    else:
        content += entry

    db_path.write_text(content)
    log.info(f"Experiments DB updated for {date}: net=${net:.2f}")
