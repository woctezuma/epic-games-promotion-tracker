from typing import Any


def get_total_num_store_elements(store_data: dict[str, Any]) -> int:
    return store_data["paging"]["total"]


def get_store_elements(store_data: dict[str, Any]) -> list[dict[str, Any]]:
    return store_data["elements"]
