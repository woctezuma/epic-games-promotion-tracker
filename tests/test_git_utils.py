from src.git_utils import (
    bytes_to_str,
    extract_games,
    extract_new_games,
    filter_additions,
    filter_deletions,
)

DIFF_STDOUT = "\n".join(
    [
        "diff --git a/docs/by_game_slug.md b/docs/by_game_slug.md",
        "+|#|Game Slug|Game Name|Base Price|Discount (%)|Starts|Ends|",
        "+|---|---|---|---|---|---|---|",
        "+|#|game-a|Game A|19,99€|100|2025-01-01 00h|2025-01-08 00h|",
        "+|#|game-b|Game B|29,99€|50|2025-01-01 00h|2025-01-08 00h|",
        "-|#|game-b|Game B|29,99€|50|2025-01-01 00h|2025-01-08 00h|",
        " |#|game-c|Game C|9,99€|0|2025-01-01 00h|2025-01-08 00h|",
    ]
)


class TestBytesToStr:
    def test_decodes_utf8(self):
        assert bytes_to_str("héllo".encode()) == "héllo"


class TestFilterDiff:
    def test_filter_additions(self):
        additions = filter_additions(DIFF_STDOUT)
        assert len(additions) == 4
        assert all(line.startswith("+|") for line in additions)

    def test_filter_deletions(self):
        deletions = filter_deletions(DIFF_STDOUT)
        assert len(deletions) == 1
        assert deletions[0].startswith("-|")


class TestExtractGames:
    def test_extracts_slug_from_lines(self):
        games = extract_games(["+|#|game-a|Game A|", "+|short"])
        assert games == ["game-a"]

    def test_empty_input(self):
        assert extract_games([]) == []


class TestExtractNewGames:
    def test_added_minus_deleted_and_dummy(self):
        assert sorted(extract_new_games(DIFF_STDOUT)) == ["game-a"]

    def test_empty_diff(self):
        assert extract_new_games("") == []
