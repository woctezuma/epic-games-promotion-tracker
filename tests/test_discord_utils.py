from unittest.mock import MagicMock, patch

import requests

from src.discord_utils import (
    format_discord_message,
    get_webhook_url,
    post_message_to_discord,
)


def _make_response(status_code: int) -> MagicMock:
    response = MagicMock(spec=requests.Response)
    response.status_code = status_code
    response.ok = 200 <= status_code < 300
    return response


class TestGetWebhookUrl:
    def test_url_contains_webhook_id(self):
        assert get_webhook_url("abc123") == "https://discord.com/api/webhooks/abc123"


class TestFormatDiscordMessage:
    def test_empty_games_returns_empty_message(self):
        assert format_discord_message([], header="Header") == ""

    def test_games_are_sorted_with_header(self):
        message = format_discord_message(["B", "A"], header="Header")
        assert message == "Header\n- A\n- B"

    def test_no_header(self):
        assert format_discord_message(["A"]) == "\n- A"


class TestPostMessageToDiscord:
    def test_none_webhook_id_returns_none(self):
        assert post_message_to_discord("message", None) is None

    def test_empty_message_returns_none(self):
        assert post_message_to_discord("", "webhook-id") is None

    @patch("src.discord_utils.time.sleep")
    @patch("src.discord_utils.requests.post")
    def test_successful_post(self, mock_post, mock_sleep):
        mock_post.return_value = _make_response(204)
        response = post_message_to_discord("message", "webhook-id")
        assert response is not None
        assert response.status_code == 204
        assert mock_post.call_count == 1
        mock_sleep.assert_not_called()

    @patch("src.discord_utils.time.sleep")
    @patch("src.discord_utils.requests.post")
    def test_retries_on_rate_limit_then_succeeds(self, mock_post, mock_sleep):
        mock_post.side_effect = [_make_response(429), _make_response(204)]
        response = post_message_to_discord("message", "webhook-id")
        assert response is not None
        assert response.status_code == 204
        assert mock_post.call_count == 2
        assert mock_sleep.call_count == 1

    @patch("src.discord_utils.time.sleep")
    @patch("src.discord_utils.requests.post")
    def test_does_not_retry_on_non_retryable_status(self, mock_post, mock_sleep):
        mock_post.return_value = _make_response(403)
        response = post_message_to_discord("message", "webhook-id")
        assert response is not None
        assert response.status_code == 403
        assert mock_post.call_count == 1
        mock_sleep.assert_not_called()

    @patch("src.discord_utils.time.sleep")
    @patch("src.discord_utils.requests.post")
    def test_gives_up_after_max_retries(self, mock_post, mock_sleep):
        mock_post.return_value = _make_response(500)
        response = post_message_to_discord("message", "webhook-id", max_retries=3)
        assert response is not None
        assert response.status_code == 500
        assert mock_post.call_count == 3
        assert mock_sleep.call_count == 2

    @patch("src.discord_utils.time.sleep")
    @patch("src.discord_utils.requests.post")
    def test_retries_on_connection_error(self, mock_post, mock_sleep):
        mock_post.side_effect = [
            requests.ConnectionError("boom"),
            _make_response(204),
        ]
        response = post_message_to_discord("message", "webhook-id")
        assert response is not None
        assert response.status_code == 204
        assert mock_post.call_count == 2

    @patch("src.discord_utils.time.sleep")
    @patch("src.discord_utils.requests.post")
    def test_returns_none_when_all_attempts_raise(self, mock_post, mock_sleep):
        mock_post.side_effect = requests.ConnectionError("boom")
        response = post_message_to_discord("message", "webhook-id", max_retries=2)
        assert response is None
        assert mock_post.call_count == 2
