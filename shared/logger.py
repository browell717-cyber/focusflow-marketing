"""
Shared logger for all FocusFlow marketing agents.
Logs to console + timestamped file in logs/
"""

import logging
import sys
from datetime import datetime
from pathlib import Path


def get_logger(agent_name: str) -> logging.Logger:
    """
    Create a logger for an agent. Writes to:
      - Console (INFO+)
      - logs/{agent_name}_{date}.log (DEBUG+)
    """
    logs_dir = Path(__file__).parent.parent / "logs"
    logs_dir.mkdir(exist_ok=True)

    log_file = logs_dir / f"{agent_name}_{datetime.now().strftime('%Y%m%d')}.log"

    logger = logging.getLogger(agent_name)
    logger.setLevel(logging.DEBUG)

    # Avoid duplicate handlers if called multiple times
    if logger.handlers:
        return logger

    fmt = logging.Formatter(
        "%(asctime)s [%(name)s] %(levelname)s — %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console handler
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # File handler
    fh = logging.FileHandler(log_file)
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    return logger
