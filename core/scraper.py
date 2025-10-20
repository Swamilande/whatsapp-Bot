"""Scraper module: fetches opportunities from configured sources.

For this prototype the scraper will mock network responses for the example.com endpoints
and extract using provided selectors. It returns a list of dicts with keys: title, link, description, date, source.
"""
from typing import List, Dict
import json
import requests
from bs4 import BeautifulSoup
from loguru import logger
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parents[1] / "config" / "sources.json"


def load_sources():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f).get("sources", [])


def fetch_html(url: str) -> str:
    # For demo, we'll return a small mocked HTML for the example.com endpoints.
    logger.debug(f"Fetching URL: {url}")
    if "internshala-mock" in url:
        return """
        <html><body>
          <div class="opportunity"><a class="link" href="https://internshala.example/1"><h3 class="title">Internship: Backend Engineer</h3></a><p class="desc">Work on APIs.</p><span class="date">2025-11-01</span></div>
          <div class="opportunity"><a class="link" href="https://internshala.example/2"><h3 class="title">Internship: Data Science</h3></a><p class="desc">ML projects.</p><span class="date">2025-12-01</span></div>
        </body></html>
        """
    if "devpost-mock" in url:
        return """
        <html><body>
          <div class="project"><a class="project-link" href="https://devpost.example/1"><h3 class="project-title">Hackathon: Build for Good</h3></a><p class="project-desc">Win prizes.</p><span class="project-date">2025-10-20</span></div>
        </body></html>
        """
    if "unstop-mock" in url:
        return """
        <html><body>
          <div class="event"><a class="event-link" href="https://unstop.example/1"><h3 class="event-title">Webinar: Careers in Tech</h3></a><p class="event-desc">Career guidance.</p><span class="event-date">2025-10-25</span></div>
        </body></html>
        """

    # Fallback to live fetch (not used in tests)
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    return resp.text


def parse_html(html: str, selector: str, fields: Dict[str, str]) -> List[Dict]:
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for node in soup.select(selector):
        item = {}
        for key, sel in fields.items():
            el = node.select_one(sel)
            if el:
                text = el.get_text(strip=True)
                # link handling
                if key == "link":
                    href = el.get("href") or el.get("data-href")
                    item["link"] = href if href else text
                else:
                    item[key] = text
            else:
                item[key] = ""
        items.append(item)
    return items


def scrape_all() -> List[Dict]:
    """Load sources and return a flattened list of scraped opportunity dicts."""
    sources = load_sources()
    results = []
    for src in sources:
        try:
            html = fetch_html(src["url"])
            parsed = parse_html(html, src.get("selector", ""), src.get("fields", {}))
            for p in parsed:
                p["source"] = src.get("name")
            results.extend(parsed)
            logger.info(f"Scraped {len(parsed)} items from {src.get('name')}")
        except Exception as e:
            logger.exception(f"Error scraping {src.get('name')}: {e}")
    return results


if __name__ == "__main__":
    print(scrape_all())
