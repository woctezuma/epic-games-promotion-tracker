import argparse
import os
from pathlib import Path
from typing import Any

from src.data_utils import PROMOTION_DATA_FNAME
from src.download_utils import download_upcoming_promotions
from src.export_utils import write_markdown_files
from src.json_utils import load_json, save_json
from src.utils import unique


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch Epic Games promotion data.")
    parser.add_argument(
        "--force-update",
        action="store_true",
        default=os.environ.get("FORCE_UPDATE", "").lower() in ("1", "true", "yes"),
        help="Force re-download of promotion data even if cached JSON exists.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    force_update = args.force_update

    if force_update or not Path(PROMOTION_DATA_FNAME).exists():
        print("Updating JSON.")
        data = download_upcoming_promotions(include_dlc=False)
        data = sorted(data, key=lambda x: (x["title"], x["startDate"], -x["discountPercentage"]))
        save_json(data, PROMOTION_DATA_FNAME, prettify=True)
    else:
        data: list[dict[str, Any]] = load_json(PROMOTION_DATA_FNAME)

    print("Updating Markown.")
    data = unique(data)
    write_markdown_files(data)


if __name__ == "__main__":
    main()
