#!/usr/bin/env python3
"""Generate index/feed.json, this archive's public competition feed.

The feed is one source object (id, name, country, events). A tracker copies it
by hand into its own sources directory. This script does not write that copy
and does not read other archives.

    python3 tools/feed.py           # write index/feed.json
    python3 tools/feed.py --check   # exit non-zero if the file is stale

The output is deterministic: events are sorted by id, and no timestamp is
embedded, so a rerun over unchanged metadata produces no diff.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FEED_PATH = ROOT / "index" / "feed.json"
YEAR_MIN, YEAR_MAX = 1900, 2100

SOURCE_ID = "id"
SOURCE_NAME = "Indonesia"
SOURCE_COUNTRY = "ID"


def load_yaml(path: Path) -> dict | None:
    """Load a metadata file, or return None when it is absent or unreadable."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None

    try:
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        print(f"skipping {path}: {exc}", file=sys.stderr)
        return None

    if not isinstance(data, dict):
        print(f"skipping {path}: not a YAML object", file=sys.stderr)
        return None
    return data


def year_dir(path: Path) -> int | None:
    name = path.name
    if not name.isdigit():
        return None
    year = int(name)
    if not (YEAR_MIN <= year <= YEAR_MAX):
        return None
    return year


def text(value) -> str | None:
    if not isinstance(value, str):
        return None
    stripped = value.strip()
    return stripped or None


def iso_date(value) -> str | None:
    if value is None or value == "":
        return None
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return text(value)


def whole_number(value) -> int | None:
    if isinstance(value, bool) or not isinstance(value, int):
        return None
    if value < 0:
        return None
    return value


def reference(item: dict) -> dict | None:
    kind = text(item.get("type"))
    if kind is None:
        return None
    ref = {"type": kind}
    title = text(item.get("title"))
    url = text(item.get("url"))
    if title is not None:
        ref["title"] = title
    if url is not None:
        ref["url"] = url
    return ref


def split_references(raw) -> tuple[list[dict], list[dict]]:
    refs: list[dict] = []
    writeups: list[dict] = []
    if not isinstance(raw, list):
        return refs, writeups

    for item in raw:
        if not isinstance(item, dict):
            continue
        ref = reference(item)
        if ref is None:
            continue
        if ref["type"] == "writeup":
            url = ref.get("url")
            if not isinstance(url, str):
                continue
            writeup = {"url": url}
            title = ref.get("title")
            if isinstance(title, str):
                writeup["title"] = title
            writeups.append(writeup)
            continue
        refs.append(ref)

    refs.sort(key=lambda item: (item.get("url") or "", item.get("title") or "", item["type"]))
    writeups.sort(key=lambda item: (item["url"], item.get("title") or ""))
    return refs, writeups


def build_edition(edition_dir: Path, year: int, competition_dir: str) -> tuple[str, dict] | None:
    edition_yaml = load_yaml(edition_dir / "edition.yaml")
    if edition_yaml is None:
        return None

    dates = edition_yaml.get("dates")
    if not isinstance(dates, dict):
        dates = {}
    statistics = edition_yaml.get("statistics")
    if not isinstance(statistics, dict):
        statistics = {}

    edition: dict = {
        "name": text(edition_yaml.get("name")) or str(year),
        "slug": f"competitions/{competition_dir}/{year}",
        "archived": next(edition_dir.rglob("challenge.yaml"), None) is not None,
    }
    status = text(edition_yaml.get("status"))
    if status is not None:
        edition["status"] = status

    start = iso_date(dates.get("start"))
    end = iso_date(dates.get("end"))
    if start is not None:
        edition["date_start"] = start
    if end is not None:
        edition["date_end"] = end

    participants = whole_number(statistics.get("participant_count"))
    challenges = whole_number(statistics.get("challenge_count"))
    if participants is not None:
        edition["participant_count"] = participants
    if challenges is not None:
        edition["challenge_count"] = challenges

    refs, writeups = split_references(edition_yaml.get("references"))
    edition["refs"] = refs
    if writeups:
        edition["writeups"] = writeups
    return str(year), edition


def build_event(comp_dir: Path) -> dict | None:
    comp_yaml = load_yaml(comp_dir / "competition.yaml")
    if comp_yaml is None:
        return None

    event_id = text(comp_yaml.get("id")) or comp_dir.name
    event: dict = {
        "id": event_id,
        "name": text(comp_yaml.get("name")) or event_id,
    }
    organizer = comp_yaml.get("organizer")
    if isinstance(organizer, dict):
        organizer_name = text(organizer.get("name"))
        if organizer_name is not None:
            event["organizer"] = organizer_name
    website = text(comp_yaml.get("website"))
    if website is not None:
        event["url"] = website

    years: dict[str, dict] = {}
    for child in sorted(comp_dir.iterdir(), key=lambda path: path.name):
        if not child.is_dir():
            continue
        year = year_dir(child)
        if year is None:
            continue
        built = build_edition(child, year, comp_dir.name)
        if built is None:
            continue
        key, edition = built
        years[key] = edition

    event["years"] = years
    return event


def generate() -> dict:
    events = []
    comps_root = ROOT / "competitions"
    if comps_root.is_dir():
        for comp_dir in sorted(comps_root.iterdir(), key=lambda path: path.name):
            if not comp_dir.is_dir():
                continue
            event = build_event(comp_dir)
            if event is not None:
                events.append(event)
    events.sort(key=lambda event: event["id"])
    return {
        "id": SOURCE_ID,
        "name": SOURCE_NAME,
        "country": SOURCE_COUNTRY,
        "events": events,
    }


def render(feed: dict) -> str:
    return json.dumps(feed, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit non-zero if index/feed.json differs from regeneration",
    )
    parser.add_argument(
        "--output",
        default=str(FEED_PATH),
        help=f"write to this path instead of {FEED_PATH}",
    )
    args = parser.parse_args(argv)

    rendered = render(generate())
    output = Path(args.output)

    if args.check:
        if not output.exists():
            print(f"{output} is missing", file=sys.stderr)
            return 1
        if output.read_text(encoding="utf-8") != rendered:
            print(f"{output} is stale; run tools/feed.py", file=sys.stderr)
            return 1
        return 0

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    print(f"wrote {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
