"""Centralized logger setup using loguru."""
from loguru import logger
from pathlib import Path
import sys


def setup_logging():
    root = Path(__file__).resolve().parents[1] / "data" / "logs"
    root.mkdir(parents=True, exist_ok=True)
    log_path = root / "agent.log"
    logger.remove()
    logger.add(sys.stderr, level="INFO")
    logger.add(str(log_path), rotation="10 MB", retention="10 days", level="DEBUG")
    logger.info(f"Logging initialized. Writing to {log_path}")


setup_logging()
