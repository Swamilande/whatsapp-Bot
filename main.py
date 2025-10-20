
from core import scraper, ai_agent, deduplicate, poster, scheduler
from utils import logger
from loguru import logger as log
from config import config as cfg


def run_pipeline():
    log.info("Pipeline started")
    items = scraper.scrape_all()
  
    new_items = deduplicate.filter_new(items)
    if not new_items:
        log.info("No new items after deduplication")
        return
    summarized = ai_agent.filter_and_summarize(new_items)
    if not summarized:
        log.info("No items after AI filtering")
        return
   
    results = poster.send_messages(summarized)

    succeeded = [s for s in summarized if any(r.get("id") == s.get("id") and r.get("status") in ("posted", "mocked") for r in results)]
    if succeeded:
        deduplicate.mark_posted(succeeded)
    log.info("Pipeline finished")


def main():

    sch = scheduler.start_scheduler(run_pipeline, cron_expr=cfg.SCHEDULE_CRON)
    # Run once immediately
    run_pipeline()
    # Block to keep scheduler alive
    scheduler.block_forever()


if __name__ == "__main__":
    main()
