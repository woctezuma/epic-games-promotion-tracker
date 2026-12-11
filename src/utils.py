from typing import Any


def unique(data: list[dict[str, Any]]) -> list[dict[str, Any]]:
    unique_data: list[dict[str, Any]] = []
    for element in data:
        if element not in unique_data:
            unique_data.append(element)
    return unique_data
