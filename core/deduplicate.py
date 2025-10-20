"""Deduplication using a local JSON cache (data/cache.json)."""
from pathlib import Path
import json
from loguru import logger
from typing import List, Dict
from utils.helpers import make_hash

CACHE_PATH = Path(__file__).resolve().parents[1] / "data" / "cache.json"


def _ensure_cache():
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if not CACHE_PATH.exists():
        CACHE_PATH.write_text(json.dumps({"posted": []}, indent=2), encoding="utf-8")


def load_cache() -> Dict:
    _ensure_cache()
    return json.loads(CACHE_PATH.read_text(encoding="utf-8"))


def save_cache(data: Dict):
    CACHE_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")


def filter_new(items: List[Dict]) -> List[Dict]:
    """Return only items that haven't been posted before. Adds hash id to items.

    Items must have title + link to generate stable hash.
    """
    _ensure_cache()
    cache = load_cache()
    posted = set(cache.get("posted", []))
    new_items = []
    for it in items:
        uid = make_hash(it.get("title", "") + (it.get("link") or ""))
        it["id"] = uid
        if uid in posted:
            logger.debug(f"Skipping already posted: {it.get('title')}")
        else:
            new_items.append(it)
    return new_items


def mark_posted(items: List[Dict]):
    _ensure_cache()
    cache = load_cache()
    posted = set(cache.get("posted", []))
    for it in items:
        posted.add(it.get("id"))
    cache["posted"] = list(posted)
    save_cache(cache)
    logger.info(f"Marked {len(items)} items as posted")


if __name__ == "__main__":
    print(filter_new([{"title": "T1", "link": "http://x"}]))
