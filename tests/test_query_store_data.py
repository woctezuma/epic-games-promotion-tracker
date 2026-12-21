from unittest.mock import patch

from src.query_store_data import get_params_to_query_store_data, to_store_data


class TestGetParamsToQueryStoreData:
    def test_excludes_dlc_by_default(self):
        params = get_params_to_query_store_data(cursor=0, step=40)
        query = params["query"]
        assert "category:" in query
        assert "start: 0, count: 40" in query

    def test_includes_dlc(self):
        params = get_params_to_query_store_data(cursor=40, step=40, include_dlc=True)
        query = params["query"]
        assert "category:" not in query
        assert "start: 40, count: 40" in query


class TestToStoreData:
    @patch("src.query_store_data.send_post_request_to_api")
    def test_returns_search_store_data(self, mock_send):
        search_store = {"paging": {"count": 1, "total": 1}, "elements": []}
        mock_send.return_value = {"data": {"Catalog": {"searchStore": search_store}}}
        assert to_store_data(cursor=0, step=1) == search_store

    @patch("src.query_store_data.send_post_request_to_api")
    def test_none_response_returns_none(self, mock_send):
        mock_send.return_value = None
        assert to_store_data(cursor=0, step=1) is None

    @patch("src.query_store_data.send_post_request_to_api")
    def test_unexpected_shape_returns_none(self, mock_send):
        mock_send.return_value = {"unexpected": "shape"}
        assert to_store_data(cursor=0, step=1) is None
