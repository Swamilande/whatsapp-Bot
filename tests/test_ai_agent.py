from core import ai_agent


def test_filter_and_summarize_keeps_relevant():
    items = [{"title": "Internship Backend", "description": "APIs and backend work", "link": "http://x", "source": "mock", "date": "2025-10-10"},
             {"title": "Random Blog Post", "description": "Not relevant", "link": "http://y", "source": "mock", "date": "2025-10-11"}]
    out = ai_agent.filter_and_summarize(items)
    assert isinstance(out, list)
    titles = [o.get("title") for o in out]
    assert any("Internship" in t for t in titles)
