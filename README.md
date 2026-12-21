# Epic Games Promotion Tracker

This repository contains Python code to track upcoming promotions on the Epic Games store (EGS).

![Illustration cover][img-cover]

## Status

> [!Note]
> As of April 26, 2024, the leak is plugged: upcoming promotions (aside from giveaways) cannot be fetched from Epic Games anymore. The tracker still runs and publishes giveaway data.

## Requirements

-   Install the latest version of [Python 3.X][python-download-url].
-   Install the required packages:

```bash
pip install -r requirements.txt
```

For development (tests and linting):

```bash
pip install pytest ruff
```

## Usage

Run:
```bash
python fetch_data_for_today.py
```

Use `--force-update` (or set the `FORCE_UPDATE=1` environment variable) to bypass the cached JSON:

```bash
python fetch_data_for_today.py --force-update
```

Use `--dry-run` (or set the `DRY_RUN=1` environment variable) to print the Markdown output to stdout without writing any files:

```bash
python fetch_data_for_today.py --dry-run
```

Alternatively, schedule `update.bat` for daily runs.

## Testing

```bash
python -m pytest tests/ -v
```

## Linting

```bash
ruff check .
```

## Results

Visit [the website][tracker-website].

## References

- [`woctezuma/egs-15DaysofGames`][egs-15DaysofGames]
- [`woctezuma/epic-games-tracker`][epic-games-tracker]

<!-- Definitions -->

[img-cover]: <https://github.com/woctezuma/epic-games-promotion-tracker/wiki/img/cover.png>
[python-download-url]: <https://www.python.org/downloads/>
[tracker-website]: <https://woctezuma.github.io/epic-games-promotion-tracker/>
[egs-15DaysofGames]: <https://github.com/woctezuma/egs-15DaysofGames>
[epic-games-tracker]: <https://github.com/woctezuma/epic-games-tracker>
