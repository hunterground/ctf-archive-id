# Tools

## Fetch challenges

`fetch.py` searches and downloads challenges stored in a ctf-vault archive. It does not clone the archive. The bytes come from that archive repository, for example `https://github.com/ctf-vault/id-indonesia`, not from the upstream URLs recorded in `archives/repositories.yaml` or challenge provenance.

`--archive` accepts an archive code or the repository name from `tools/archive-sources.json`. `ID`, `id`, and `id-indonesia` all mean `ctf-vault/id-indonesia`. `global` means `ctf-vault/global`. An `owner/repo` value, a GitHub URL, a local path, and the old `ctf-archive-<code>` name are rejected.

```bash
pip install pyyaml certifi

python3 tools/fetch.py search --archive ID cars
python3 tools/fetch.py download challenge --archive id-indonesia CHALLENGE_ID
python3 tools/fetch.py download competition --archive ID tcp1p-ctf --year 2024
```

`--archive-ref` selects a branch, tag, or commit. The default is the repository's default branch. Files are written to `./downloads/<repo>/<commit>/`, keeping their archive paths. `--dest` replaces `./downloads/<repo>`. For Indonesia that directory is `./downloads/id-indonesia`. A challenge with no `original/` directory is skipped. If a competition has more than one edition, pass `--year`. Solver scripts under `solvers/` are not downloaded with the challenge distribution.

File contents are read with the Git blobs API. `GITHUB_TOKEN` or `GH_TOKEN` is sent when set, is not printed, and raises the API limit from 60 requests an hour to 5000. Existing files are left in place unless `--force` is passed.

The script can be run from any working directory:

```bash
python3 /path/to/fetch.py search --archive id-indonesia
```

## Read upstream source material

`source.py` reads files from an upstream repository **without cloning it**. It opens a blobless, single-commit partial clone (`--filter=blob:none --depth=1`) and reads only the paths you ask for, so a one-directory import from a 40 GB archive transfers only the files in that directory. It is the inverse of `fetch.py`: `fetch.py` pulls archived challenges out of `ctf-vault`, `source.py` pulls original material in.

`--source` takes an id from `archives/repositories.yaml` and reuses its recorded `url`, `commit`, and `path`, which keeps the import reproducible. `--repo` takes a URL instead. A recorded commit is preferred over `branch`, because a branch name is not an immutable reference.

```bash
# What is in the directory, and how big is it?
python3 tools/source.py list --source ctf-archives-ara-2026-sajjadium

# Import it into a challenge's original/
python3 tools/source.py fetch --source ctf-archives-ara-2026-sajjadium \
  ctfs/ARA/2026/forensic/BYOD \
  competitions/ara-ctf/2026/rounds/main/forensics/001-byod/original \
  --checksums --omissions

# One file from anywhere, based on a URL alone
python3 tools/source.py fetch --repo https://github.com/owner/repo \
  Web/Client\ Side/chall.zip path/to/original --ref <sha>
```

`list` and `fetch` take an optional `path`; it defaults to the `path` recorded for the source. `--include` and `--exclude` filter by glob against the path relative to the requested directory. `fetch` preserves directory structure, the executable bit, and symlinks, and verifies each file against the size recorded in the tree.

A destination is created if missing and must be empty unless `--force` is passed. Because files are written as given, `--force` overwrites same-named files but never deletes anything else.

### Size limit and preservation omissions

GitHub rejects any push containing a blob over 100 MiB, so downloading one only produces a file that cannot be committed. `--max-mib` (default `100`) skips such files before reading them. Each skip is reported on stderr and, with `--omissions`, printed as YAML for `challenge.yaml`:

```yaml
preservation:
  omissions:
  - path: dump.7z
    reason: >-
      110083750 bytes; exceeds the 100 MiB limit and was not downloaded.
```

Pass `--max-mib 0` to disable the cap when a file is genuinely needed and will be handled another way. `--checksums` prints the matching `preservation.checksums` list; symlinks are skipped there because they have no digest of their own.

### Git LFS and submodules

Git LFS pointers are resolved through the LFS batch API, so the real bytes are written instead of the pointer text. A submodule is not stored in the commit being read; it is reported as an omission and must be fetched separately.

### Finding external dependencies

`links` reports, without fetching, the external URLs in archived files. This finds challenges whose material lives on Google Drive, MEGA, or another host instead of in the tree.

```bash
python3 tools/source.py links competitions/ --unique
python3 tools/source.py links competitions/ara-ctf/2026 --check --unique
```

`--check` requests each URL and prints its status, which is how a dead link is caught during review. A GitHub blob URL in a README is often just a link, but a Drive or MEGA URL usually means an attachment that has to be recorded as an omission.

### Requirements

`git` 2.27 or newer on `PATH` (partial clone with `--filter`), and `pyyaml` plus `certifi` for LFS downloads:

```bash
pip install pyyaml certifi
```

`GITHUB_TOKEN` or `GH_TOKEN` is used for LFS downloads of private repositories and is never printed.

### Tests

```bash
python3 tools/source_test.py
```

The tests build throwaway local git repositories as remotes, so they need no network access and no GitHub account.

## Move solver material out of a challenge distribution

`solver_move.py` moves files from a challenge's `original/` tree to the mirrored path under
`solvers/competitions/` and regenerates that challenge's `preservation.checksums`. Use it when
material that is really a solver or exploit was archived as part of the distribution.

```bash
python3 tools/solver_move.py \
  --challenge competitions/hacktoday-ctf/2024/rounds/qualification/crypto/004-tercuri \
  --move flag.py
```

`--move` takes a path relative to `original/` and may be repeated. The mirror keeps that same
relative path, and the move is not recorded as a preservation omission. The script refuses to
overwrite an existing solver file. Empty directories left behind under `original/` are pruned.

## Archive index

`index.py` generates both machine-readable summaries in `index/`: `index/index.json` (the navigation-only summary of the archive tree that `fetch.py` reads instead of walking the tree) and `index/feed.json` (the archive's public competition feed). Run it after changing competition, edition, round, or challenge metadata:

```bash
python3 tools/index.py            # write index/index.json and index/feed.json
python3 tools/index.py --check    # exit non-zero if either file is stale
```

The index and feed are regenerated automatically by the git hooks in `.githooks/` (`pre-commit` stages them on metadata changes; `pre-push` verifies they are current before any push). Enable the hooks once per clone with `git config core.hooksPath .githooks`. There is no CI job that regenerates or validates them; the only GitHub Action (`.github/workflows/sync-tracker.yml`) pushes `index/feed.json` to the tracker.

The feed `id` is the lowercase country code (`id`) and `country` is the uppercase ISO code (`ID`). A global archive uses `id` `global` and `country` `GLOBAL`; the tracker draws no flag for that value. The tracker stores this file as `sources/id.json` and uses `country` for the flag. Each feed edition includes `slug`, the archive path `competitions/<directory>/<year>`, and `archived`, which is true when that directory contains a `challenge.yaml`. Edition references of type `writeup` are stored on that edition as `writeups` and are left out of `refs`. The feed does not include winners. Each edition also carries a tree-derived challenge count: `challenge_count` (the number of `challenge.yaml` files actually archived in the tree) and `category_counts` (`{ "web": 5, "pwn": 3 }`), the per-category spread whose sum equals `challenge_count`. Each edition may also carry `rounds`; a round includes `delivery` when `round.yaml` records `online`, `onsite`, or `hybrid`.

`extract_attachments.py` is a one-shot bootstrap that built `archives/attachments.yaml` from the
personal `missing.txt` notes. That YAML is now the canonical attachment record and is edited
directly; do not re-run the extractor against `missing.txt`.

## Metadata validation

Metadata is checked with [check-jsonschema](https://github.com/python-jsonschema/check-jsonschema).

Schema files keep their absolute `$id` values. Pass `--base-uri` so each `$ref` resolves to a file in `schemas/` instead of being fetched from the `$id` host.

From the repository root:

```bash
BASE="file://$PWD/schemas/"

check-jsonschema --base-uri "$BASE" --schemafile schemas/challenge.schema.json \
  templates/challenge.yaml schemas/examples/challenge.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/competition.schema.json \
  templates/competition.yaml schemas/examples/competition.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/edition.schema.json \
  templates/edition.yaml schemas/examples/edition.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/round.schema.json \
  templates/round.yaml schemas/examples/round.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/division.schema.json \
  templates/division.yaml schemas/examples/division.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/archive.schema.json \
  templates/archive.yaml schemas/examples/archive.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/registry.schema.json \
  archives/repositories.yaml schemas/examples/registry.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/candidate.schema.json \
  research/candidates.yaml schemas/examples/candidates.yaml
check-jsonschema --base-uri "$BASE" --schemafile schemas/attachments.schema.json \
  archives/attachments.yaml
```
