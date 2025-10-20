from core import poster


def test_send_messages_mocks():
    items = [{"id": "1", "title": "Test", "summary": "Short", "link": "http://x", "date": "2025-10-01", "source": "mock"}]
    res = poster.send_messages(items)
    assert isinstance(res, list)
    assert res[0]["status"] in ("mocked", "posted", "failed")
