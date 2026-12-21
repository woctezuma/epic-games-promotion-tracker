import time

import requests

from src.data_utils import load_discord_webhook
from src.git_utils import extract_new_games, git_diff
from src.webhook_utils import to_discord_header

BULLET_POINT_SEPARATOR = "\n- "
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 5
REQUEST_TIMEOUT_SECONDS = 10
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


def get_webhook_id(webhook_keyword: str = "id") -> str | None:
    webhook = load_discord_webhook()
    try:
        webhook_id = webhook[webhook_keyword]
    except KeyError:
        webhook_id = None
    return webhook_id


def get_webhook_url(webhook_id: str) -> str:
    return f"https://discord.com/api/webhooks/{webhook_id}"


def post_message_to_discord(
    message: str, webhook_id: str | None, max_retries: int = MAX_RETRIES
) -> requests.Response | None:
    if webhook_id is None or len(message) == 0:
        return None

    discord_url = get_webhook_url(webhook_id)
    json_data = {"content": message}
    response: requests.Response | None = None

    for attempt in range(1, max_retries + 1):
        try:
            response = requests.post(
                url=discord_url, json=json_data, timeout=REQUEST_TIMEOUT_SECONDS
            )
        except requests.RequestException as e:
            print(f"Attempt {attempt}/{max_retries} failed: {e}")
        else:
            if response.ok or response.status_code not in RETRYABLE_STATUS_CODES:
                return response
            print(f"Attempt {attempt}/{max_retries} failed: status = {response.status_code}")

        if attempt < max_retries:
            time.sleep(RETRY_DELAY_SECONDS)

    return response


def format_discord_message(games: list[str], header: str = "") -> str:
    if len(games) > 0:
        lines = [header] + sorted(games)
        message = BULLET_POINT_SEPARATOR.join(lines)
    else:
        message = ""
    return message


def post_git_diff_to_discord(
    fname: str, header: str, webhook_id: str | None = None
) -> requests.Response | None:
    if webhook_id is None:
        webhook_id = get_webhook_id()

    stdout, stderr = git_diff(fname)
    games = extract_new_games(stdout)

    message = format_discord_message(games, header=header)
    response = post_message_to_discord(message, webhook_id)

    return response


def post_git_diff_to_discord_using_keyword(
    fname: str, webhook_keyword: str
) -> requests.Response | None:
    header = to_discord_header(webhook_keyword)
    webhook_id = get_webhook_id(webhook_keyword)
    return post_git_diff_to_discord(fname, header, webhook_id=webhook_id)
