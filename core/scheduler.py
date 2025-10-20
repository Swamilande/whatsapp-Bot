"""Scheduler module to run the pipeline on schedule using APScheduler."""
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from loguru import logger
from typing import Callable
import time


def start_scheduler(job_func: Callable, cron_expr: str = "0 */6 * * *") -> BackgroundScheduler:
    """Start a background scheduler that runs job_func according to cron_expr.

    cron_expr is expected in standard 5-field cron format.
    """
    parts = cron_expr.strip().split()
    if len(parts) != 5:
        raise ValueError("cron_expr must have 5 fields: minute hour day month weekday")
    minute, hour, day, month, day_of_week = parts
    scheduler = BackgroundScheduler()
    trigger = CronTrigger(minute=minute, hour=hour, day=day, month=month, day_of_week=day_of_week)
    scheduler.add_job(job_func, trigger)
    scheduler.start()
    logger.info(f"Scheduler started with cron: {cron_expr}")
    return scheduler


def block_forever():
    try:
        while True:
            time.sleep(3600)
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped")
