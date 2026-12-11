from src.time_utils import prepare_date_for_display


class TestPrepareDateForDisplay:
    def test_valid_date(self):
        result = prepare_date_for_display("2025-01-15T14:30:00.000Z")
        assert result == "2025-01-15 14h"

    def test_none_date(self):
        assert prepare_date_for_display(None) == "N/A"

    def test_missing_data(self):
        assert prepare_date_for_display("N/A") == "N/A"
