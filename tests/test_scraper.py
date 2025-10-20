from core import scraper


def test_scrape_all_returns_list():
    items = scraper.scrape_all()
    assert isinstance(items, list)
    assert len(items) >= 1
