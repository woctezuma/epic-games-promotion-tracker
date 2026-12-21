from unittest.mock import MagicMock

import requests

from src.api import to_data


def _make_response(ok: bool, status_code: int = 200) -> MagicMock:
    response = MagicMock(spec=requests.Response)
    response.ok = ok
    response.status_code = status_code
    return response


class TestToData:
    def test_ok_response_returns_json(self):
        response = _make_response(ok=True)
        response.json.return_value = {"data": {"key": "value"}}
        assert to_data(response) == {"data": {"key": "value"}}

    def test_error_response_returns_none(self):
        response = _make_response(ok=False, status_code=403)
        assert to_data(response, verbose=False) is None

    def test_error_response_prints_status_when_verbose(self, capsys):
        response = _make_response(ok=False, status_code=403)
        to_data(response, verbose=True)
        assert "403" in capsys.readouterr().out
