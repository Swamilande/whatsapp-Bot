"""AI Agent: filter and summarize opportunities using OpenAI (mockable)."""
from typing import List, Dict
from loguru import logger
import os
import openai
from config import config as cfg


def _has_api_key() -> bool:
    return bool(cfg.OPENAI_API_KEY)


def summarize_item(item: Dict) -> Dict:
    """Return a summary dict for an opportunity.

    Uses OpenAI if key present, otherwise a simple heuristic summary.
    """
    prompt = f"Summarize the following opportunity for a student audience:\nTitle: {item.get('title')}\nDescription: {item.get('description')}\nLink: {item.get('link')}\nSource: {item.get('source')}\nDate: {item.get('date')}"
    logger.debug(f"Summarizing item: {item.get('title')}")
    if _has_api_key():
        openai.api_key = cfg.OPENAI_API_KEY
        try:
            resp = openai.ChatCompletion.create(
                model=cfg.MODEL_NAME,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=200,
                temperature=0.2,
            )
            summary = resp.choices[0].message.content.strip()
        except Exception as e:
            logger.exception("OpenAI error, falling back to local summarizer")
            summary = _local_summarize(item)
    else:
        summary = _local_summarize(item)

    return {"id": item.get("id"), "title": item.get("title"), "summary": summary, "link": item.get("link"), "date": item.get("date"), "source": item.get("source")}


def _local_summarize(item: Dict) -> str:
    parts = []
    if item.get("title"):
        parts.append(item.get("title"))
    if item.get("description"):
        desc = item.get("description")
        parts.append(desc if len(desc) < 200 else desc[:197] + "...")
    if item.get("date"):
        parts.append(f"Date: {item.get('date')}")
    parts.append(f"Source: {item.get('source')}")
    return " — ".join(parts)


def filter_and_summarize(items: List[Dict]) -> List[Dict]:
    """Filter out irrelevant items and summarize the rest.

    For prototype, we'll keep items whose title or description contains certain keywords.
    """
    keywords = ["intern", "internship", "hackathon", "webinar", "competition", "project", "opportunity"]
    keep = []
    for it in items:
        text = (it.get("title", "") + " " + it.get("description", "")).lower()
        if any(k in text for k in keywords):
            keep.append(it)
        else:
            logger.debug(f"Filtered out item (no keywords): {it.get('title')}")

    summaries = [summarize_item(i) for i in keep]
    logger.info(f"Summarized {len(summaries)} items")
    return summaries


if __name__ == "__main__":
    print(filter_and_summarize([{"title": "Internship: Test", "description": "Do stuff", "link": "http://x", "source": "mock", "date": "2025-10-10", "id": "1"}]))
