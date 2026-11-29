# Index

This directory holds the generated, machine-readable navigation index: `index/index.json`.

The index maps `competition -> edition -> division (optional) -> round -> challenge`, and every entity carries its filesystem `path`, so a consumer can locate any challenge without walking the archive tree or parsing `challenge.yaml` files.

## Generation

The index is generated from the canonical metadata under `competitions/` by:

```bash
python3 tools/index.py           # write index/index.json
python3 tools/index.py --check   # exit non-zero if the file is stale
```

Output is deterministic (entities sorted by stable identifiers, no timestamp), so a rerun over unchanged metadata produces no diff. Do not hand-edit `index/index.json`; it is reproducible from `competitions/`.

A GitHub Action (`.github/workflows/index.yml`) regenerates and commits the index when `competitions/` changes.

## Schema

`index/index.json` conforms to `schemas/index.schema.json`. Each node:

- `competition`: `id`, `name`, `path`, `editions`
- `edition`: `year` (integer), `name`, `path`, `divisions`, `rounds`
- `division`: `id`, `name`
- `round`: `id`, `name`, `division_id` (null for undivided editions), `path`, `challenges`
- `challenge`: `id`, `name`, `slug`, `category`, `path`

`path` always reflects the actual on-disk directory (which can differ from the `slug` field). The index is navigation-only; authoritative facts live in the per-entity YAML files.

## Consumers

`tools/fetch.py` reads `index/index.json` to discover competitions and challenges, instead of walking the tree.

## Public feed

`index/feed.json` is a separate generated file: one public feed for this archive (`id`, `name`, `country`, `events`). `tools/feed.py` writes it from competition and edition metadata. It is not part of the navigation index.

The Public CTF Tracker does not read this file. A tracker keeps its own copy under `sources/`. Each edition has a `slug` of `competitions/<directory>/<year>` and `archived`, true when a `challenge.yaml` is present. Writeups are edition references of type `writeup`. The feed omits winners, because this archive does not record them.
