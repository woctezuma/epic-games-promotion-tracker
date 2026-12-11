from typing import Any

import cloudscraper
import requests

GRAPHQL_API_URL = "https://store.epicgames.com/graphql"


def send_post_request_to_api(
    json_data: dict[str, Any], verbose: bool = True
) -> dict[str, Any] | None:
    scraper = cloudscraper.create_scraper()
    r = scraper.post(GRAPHQL_API_URL, json=json_data)
    return to_data(r, verbose=verbose)


def to_data(response: requests.Response, verbose: bool = True) -> dict[str, Any] | None:
    if response.ok:
        data = response.json()
    else:
        data = None
        if verbose:
            print(f"Status code = {response.status_code}")
    return data
