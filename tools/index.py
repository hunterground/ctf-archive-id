#!/usr/bin/env python3
"""Generate index/index.json, the navigation-only summary of the archive tree.

The index maps competition -> edition -> division (optional) -> round -> challenge,
and every entity carries its filesystem path so consumers (for example fetch.py)
never walk the tree or parse challenge.yaml themselves.

    python3 tools/index.py           # write index/index.json
    python3 tools/index.py --check   # exit non-zero if the file is stale

The output is deterministic: entities are sorted by their stable identifiers, and
no timestamp is embedded, so a rerun over unchanged metadata produces no diff.
"""

from __future__ import annotations
from pathlib    import Path
import argparse
import json
import sys
import yaml

ROOT           = Path(__file__).resolve().parent.parent
INDEX_PATH     = ROOT / "index" / "index.json"
SCHEMA_VERSION = "1.0"

YEAR_MIN, YEAR_MAX = 1900, 2100


def load_yaml(path: Path) -> dict | None:
    """
    Load a metadata file, or return None when it is absent or unreadable.

    A missing optional record (for example round.yaml) is not an error, so it is
    returned quietly; only malformed YAML is reported.
    """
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


def string(value) -> str:
    return str(value or "")


def build_competition(comp_dir: Path) -> dict | None:
    comp_yaml = load_yaml(comp_dir / "competition.yaml")
    if comp_yaml is None:
        return None

    comp_id = string(comp_yaml.get("id") or comp_dir.name)
    editions = []
    for year_dir_path in sorted(comp_dir.iterdir(), key=lambda p: p.name):
        if not year_dir_path.is_dir():
            continue

        year = year_dir(year_dir_path)
        if year is None:
            continue

        edition = build_edition(comp_id, year_dir_path, year)
        if edition is not None:
            editions.append(edition)
    editions.sort(key=lambda e: e["year"])
    return {
        "id": comp_id,
        "name": string(comp_yaml.get("name") or comp_id),
        "path": f"competitions/{comp_id}",
        "editions": editions,
    }


def build_edition(comp_id: str, edition_dir: Path, year: int) -> dict | None:
    edition_yaml = load_yaml(edition_dir / "edition.yaml")
    if edition_yaml is None:
        return None

    edition = {
        "year":      year,
        "name":      string(edition_yaml.get("name") or edition_dir.name),
        "path":      f"competitions/{comp_id}/{year}",
        "divisions": [],
        "rounds":    [],
    }

    divisions_dir = edition_dir / "divisions"
    rounds_dir    = edition_dir / "rounds"

    if divisions_dir.is_dir():
        for div_dir in sorted(divisions_dir.iterdir(), key=lambda p: p.name):
            if not div_dir.is_dir():
                continue

            div_yaml = load_yaml(div_dir / "division.yaml")
            div_id   = string((div_yaml or {}).get("id") or div_dir.name)
            div_name = string((div_yaml or {}).get("name") or div_id)
            edition["divisions"].append({"id": div_id, "name": div_name})
            div_rounds = div_dir / "rounds"
            if div_rounds.is_dir():
                for round_dir in sorted(div_rounds.iterdir(), key=lambda p: p.name):
                    round_entry = build_round(
                        comp_id, year, div_id, round_dir
                    )
                    if round_entry is not None:
                        edition["rounds"].append(round_entry)
    elif rounds_dir.is_dir():
        for round_dir in sorted(rounds_dir.iterdir(), key=lambda p: p.name):
            round_entry = build_round(comp_id, year, None, round_dir)
            if round_entry is not None:
                edition["rounds"].append(round_entry)

    edition["divisions"].sort(key=lambda d: d["id"])
    edition["rounds"].sort(key=lambda r: r["path"])
    return edition


def build_round(comp_id: str, year: int, division_id: str | None, round_dir: Path) -> dict | None:
    round_yaml = load_yaml(round_dir / "round.yaml")
    # The round directory itself is navigable even when round.yaml is absent
    # (some editions archive challenges without a round record). Fall back to
    # the directory name for id and name in that case.
    round_id   = string((round_yaml or {}).get("id") or round_dir.name)
    round_name = string((round_yaml or {}).get("name") or round_id)
    round_path = f"competitions/{comp_id}/{year}/rounds/{round_id}"
    if division_id:
        round_path = f"competitions/{comp_id}/{year}/divisions/{division_id}/rounds/{round_id}"

    challenges = []
    for category_dir in sorted(round_dir.iterdir(), key=lambda p: p.name):
        if not category_dir.is_dir():
            continue

        category = category_dir.name
        for slug_dir in sorted(category_dir.iterdir(), key=lambda p: p.name):
            if not slug_dir.is_dir():
                continue
            challenge = build_challenge(
                comp_id, year, division_id, round_id, category, slug_dir
            )
            if challenge is not None:
                challenges.append(challenge)
    challenges.sort(key=lambda c: c["path"])

    return {
        "id":          round_id,
        "name":        round_name,
        "division_id": division_id,
        "path":        round_path,
        "challenges":  challenges,
    }


def build_challenge(
    comp_id:        str,
    year:           int,
    division_id:    str | None,
    round_id:       str,
    category:       str,
    slug_dir:       Path,
) -> dict | None:
    challenge_yaml = load_yaml(slug_dir / "challenge.yaml")
    if challenge_yaml is None:
        return None

    slug = string(challenge_yaml.get("slug") or slug_dir.name)
    # path is the real on-disk directory name, which can differ from the slug
    # field (e.g. hology-ctf/2024 .../pwn/phonebook has slug "004-phonebook").
    base = f"competitions/{comp_id}/{year}"
    if division_id:
        base += f"/divisions/{division_id}"
    base += f"/rounds/{round_id}/{category}/{slug_dir.name}"

    return {
        "id":       string(challenge_yaml.get("id") or slug),
        "name":     string(challenge_yaml.get("name") or slug),
        "slug":     slug,
        "category": string(challenge_yaml.get("category") or category),
        "path":     base,
    }


def generate() -> dict:
    competitions = []
    comps_root   = ROOT / "competitions"
    if not comps_root.is_dir():
        return {"schema_version": SCHEMA_VERSION, "competitions": competitions}

    for comp_dir in sorted(comps_root.iterdir(), key=lambda p: p.name):
        if not comp_dir.is_dir():
            continue
        competition = build_competition(comp_dir)
        if competition is not None:
            competitions.append(competition)
    competitions.sort(key=lambda c: c["id"])
    return {"schema_version": SCHEMA_VERSION, "competitions": competitions}


def render(index: dict) -> str:
    return json.dumps(index, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit non-zero if index/index.json differs from regeneration",
    )
    parser.add_argument(
        "--output",
        default=str(INDEX_PATH),
        help=f"write to this path instead of {INDEX_PATH}",
    )
    args = parser.parse_args(argv)

    rendered = render(generate())
    output   = Path(args.output)

    if args.check:
        if not output.exists():
            print(f"{output} is missing", file=sys.stderr)
            return 1
        if output.read_text(encoding="utf-8") != rendered:
            print(f"{output} is stale; run tools/index.py", file=sys.stderr)
            return 1
        return 0

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    print(f"wrote {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
