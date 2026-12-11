from typing import Any


def filter_in_free_games(data: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [e for e in data if e["isFree"]]
