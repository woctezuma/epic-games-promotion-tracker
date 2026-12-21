from src.parse_store_data import get_store_elements, get_total_num_store_elements


def _make_store_data():
    return {
        "paging": {"count": 2, "total": 42},
        "elements": [{"title": "Game A"}, {"title": "Game B"}],
    }


class TestGetTotalNumStoreElements:
    def test_returns_total(self):
        assert get_total_num_store_elements(_make_store_data()) == 42


class TestGetStoreElements:
    def test_returns_elements(self):
        elements = get_store_elements(_make_store_data())
        assert len(elements) == 2
        assert elements[0]["title"] == "Game A"

    def test_empty_elements(self):
        store_data = {"paging": {"count": 0, "total": 0}, "elements": []}
        assert get_store_elements(store_data) == []
