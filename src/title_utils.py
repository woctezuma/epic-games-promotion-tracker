from typing import Any

from src.markdown_utils import MISSING_DATA, TITLE_FIELDS


def format_titles_for_display(data: list[dict[str, Any]]) -> list[dict[str, Any]]:
    for entry in data:
        format_titles_in_dict(entry)

    return data


def format_titles_in_dict(entry: dict[str, Any]) -> None:
    for k in TITLE_FIELDS:
        entry[k] = prepare_title_for_display(entry[k])


def prepare_title_for_display(title: str) -> str:
    if title is None:
        output = MISSING_DATA
    else:
        output = remove_spurious_spaces(title)
        output = escape_ambiguous_characters(output)
    return output


def remove_spurious_spaces(title: str) -> str:
    return " ".join(title.split())


def escape_ambiguous_characters(title: str) -> str:
    ambiguous_character = "|"
    escape_character = "\\"
    return title.replace(ambiguous_character, escape_character + ambiguous_character)
