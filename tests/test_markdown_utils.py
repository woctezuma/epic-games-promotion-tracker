from src.markdown_utils import format_data_as_markdown, get_headers_line, get_separator_line


class TestFormatDataAsMarkdown:
    def test_basic_output(self):
        data = [
            {
                "slug": "game-a",
                "title": "Game A",
                "originalPrice": "10,00€",
                "discountPercentage": 100,
                "startDate": "2025-01-01 00h",
                "endDate": "2025-01-08 00h",
            }
        ]
        lines = format_data_as_markdown(data)
        assert len(lines) == 3
        assert "Game A" in lines[2]
        assert "game-a" in lines[2]

    def test_empty_data(self):
        lines = format_data_as_markdown([])
        assert len(lines) == 2
        assert lines[0] == get_headers_line()
        assert lines[1] == get_separator_line()

    def test_numbered_rows(self):
        data = [
            {
                "slug": "g",
                "title": "G",
                "originalPrice": "1,00€",
                "discountPercentage": 50,
                "startDate": "2025-01-01 00h",
                "endDate": "2025-01-08 00h",
            }
        ]
        lines = format_data_as_markdown(data, number_rows=True)
        assert lines[2].startswith("|1|")
