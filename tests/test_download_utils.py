from unittest.mock import patch

import pytest

from src.download_utils import download_upcoming_promotions


@patch("src.download_utils.extract_upcoming_promos_from_several_elements")
@patch("src.download_utils.download_store_elements")
class TestDownloadUpcomingPromotions:
    def test_success_on_first_attempt(self, mock_download, mock_extract):
        mock_download.return_value = [{"title": "Game A"}]
        mock_extract.return_value = [{"slug": "game-a"}]

        result = download_upcoming_promotions()

        assert result == [{"slug": "game-a"}]
        assert mock_download.call_count == 1

    @patch("src.download_utils.time.sleep")
    def test_retries_then_succeeds(self, mock_sleep, mock_download, mock_extract):
        mock_download.side_effect = [
            ConnectionError("boom"),
            ConnectionError("boom"),
            [{"title": "Game A"}],
        ]
        mock_extract.return_value = [{"slug": "game-a"}]

        result = download_upcoming_promotions(max_retries=3)

        assert result == [{"slug": "game-a"}]
        assert mock_download.call_count == 3
        assert mock_sleep.call_count == 2

    @patch("src.download_utils.time.sleep")
    def test_raises_after_max_retries(self, mock_sleep, mock_download, mock_extract):
        mock_download.side_effect = ConnectionError("boom")

        with pytest.raises(RuntimeError, match="after 2 attempts"):
            download_upcoming_promotions(max_retries=2)

        assert mock_download.call_count == 2
        assert mock_sleep.call_count == 1
