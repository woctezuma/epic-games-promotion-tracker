from src.utils import unique


class TestUnique:
    def test_removes_duplicates_preserving_order(self):
        data = [
            {"title": "A"},
            {"title": "B"},
            {"title": "A"},
            {"title": "C"},
            {"title": "B"},
        ]
        result = unique(data)
        assert result == [{"title": "A"}, {"title": "B"}, {"title": "C"}]

    def test_empty_input(self):
        assert unique([]) == []

    def test_all_unique(self):
        data = [{"title": "A"}, {"title": "B"}]
        assert unique(data) == data
