from src.webhook_utils import (
    DISCORD_FREE_HEADER,
    DISCORD_NEW_HEADER,
    DISCORD_TROPHY_HEADER,
    to_discord_header,
)


class TestToDiscordHeader:
    def test_free_keyword(self):
        assert to_discord_header("free") == DISCORD_FREE_HEADER

    def test_new_keyword(self):
        assert to_discord_header("new") == DISCORD_NEW_HEADER

    def test_trophy_keyword(self):
        assert to_discord_header("trophy") == DISCORD_TROPHY_HEADER

    def test_unknown_keyword(self):
        assert to_discord_header("unknown") == ""
