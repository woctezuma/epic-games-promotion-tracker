import json

import pytest

from src.json_utils import load_json, load_json_failsafe, save_json


class TestSaveAndLoadJson:
    def test_roundtrip(self, tmp_path):
        fname = str(tmp_path / "data.json")
        data = [{"title": "Game A", "price": 1999}]
        save_json(data, fname)
        assert load_json(fname) == data

    def test_creates_parent_directories(self, tmp_path):
        fname = str(tmp_path / "nested" / "dir" / "data.json")
        save_json({"a": 1}, fname)
        assert load_json(fname) == {"a": 1}

    def test_prettify(self, tmp_path):
        fname = str(tmp_path / "data.json")
        save_json({"b": 1, "a": 2}, fname, prettify=True)
        with open(fname, encoding="utf8") as f:
            content = f.read()
        assert content == json.dumps({"a": 2, "b": 1}, indent=2, sort_keys=True)


class TestLoadJsonFailsafe:
    def test_missing_file_returns_empty_dict(self, tmp_path):
        fname = str(tmp_path / "missing.json")
        assert load_json_failsafe(fname) == {}

    def test_existing_file_returns_data(self, tmp_path):
        fname = str(tmp_path / "data.json")
        save_json({"a": 1}, fname)
        assert load_json_failsafe(fname) == {"a": 1}


class TestLoadJson:
    def test_missing_file_raises(self, tmp_path):
        with pytest.raises(FileNotFoundError):
            load_json(str(tmp_path / "missing.json"))
