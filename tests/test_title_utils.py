from src.title_utils import (
    escape_ambiguous_characters,
    format_titles_for_display,
    prepare_title_for_display,
    remove_spurious_spaces,
)


class TestPrepareTitleForDisplay:
    def test_none_title(self):
        assert prepare_title_for_display(None) == "N/A"

    def test_valid_title(self):
        assert prepare_title_for_display("My Game") == "My Game"


class TestRemoveSpuriousSpaces:
    def test_collapses_whitespace(self):
        assert remove_spurious_spaces("  My   Game \n") == "My Game"

    def test_already_clean(self):
        assert remove_spurious_spaces("My Game") == "My Game"


class TestEscapeAmbiguousCharacters:
    def test_escapes_pipe(self):
        assert escape_ambiguous_characters("A|B") == "A\\|B"

    def test_no_pipe(self):
        assert escape_ambiguous_characters("AB") == "AB"


class TestFormatTitlesForDisplay:
    def test_formats_title_in_place(self):
        data = [{"title": " My  |Game "}]
        result = format_titles_for_display(data)
        assert result[0]["title"] == "My \\|Game"
