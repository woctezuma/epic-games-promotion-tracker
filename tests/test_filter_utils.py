from src.filter_utils import filter_in_free_games


class TestFilterInFreeGames:
    def test_filters_only_free_games(self):
        data = [
            {"title": "Free Game", "isFree": True},
            {"title": "Paid Game", "isFree": False},
            {"title": "Another Free", "isFree": True},
        ]
        result = filter_in_free_games(data)
        assert len(result) == 2
        assert all(e["isFree"] for e in result)

    def test_empty_input(self):
        assert filter_in_free_games([]) == []

    def test_no_free_games(self):
        data = [{"title": "Paid", "isFree": False}]
        assert filter_in_free_games(data) == []
