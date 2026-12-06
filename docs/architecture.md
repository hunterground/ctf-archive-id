# Architecture

## Design goals

- Preserve actual challenge materials, not only links.
- Keep the archive independent of any CTF platform or runtime.
- Make the directory tree understandable without specialized tooling.
- Keep metadata machine-readable and stable.
- Preserve provenance and licensing information.
- Support competitions with and without divisions.

## Repository as source of truth

Competition records, metadata, and authorized challenge materials live in Git. The `index/` directory holds the generated discovery index, `index/index.json`, which is reproducible from source metadata by `tools/index.py`. The same script also writes `index/feed.json`, the archive's public competition feed.

Both files are regenerated locally by the git hooks in `.githooks/` (`pre-commit` regenerates and stages them on metadata changes; `pre-push` verifies they are current). This keeps the committed index always in sync with the metadata and removes the need for any CI job that regenerates or validates them. The only GitHub Action (`.github/workflows/sync-tracker.yml`) pushes `index/feed.json` to the tracker.

## Feed distribution to the tracker

The Public CTF Tracker is a separate repository (`hunterground/ctf-archive-tracker`) that renders the archive's public feed. When a push to `master` updates `index/feed.json`, the archive's GitHub Action (`sync-tracker.yml`) pushes it into the tracker as `sources/id.json` using a short-lived GitHub App installation token. The filename and the feed `id` are the lowercase country code; `country` in the feed stays `ID`, which is what the tracker uses for the flag. The tracker's own deploy workflow reacts to the `sources/**` change and redeploys, so the feed reaches the dashboard with no manual copy step.

To enable this, configure these repository secrets: `TRACKER_APP_ID` and `TRACKER_APP_PEM` (a GitHub App installed on `hunterground/ctf-archive-tracker` with Contents read/write). `TRACKER_APP_ID` is the app's Client ID, passed to `actions/create-github-app-token` as `client-id`. The workflow requests a token for that repository. The archive workflow never modifies tracker files other than its own `sources/id.json`.

## Discovery layer

`index/index.json` is the machine-readable navigation summary of the archive. It maps `Competition → Edition → Division (optional) → Round → Challenge`, and every entity carries its filesystem `path`. Consumers such as `tools/fetch.py` read this single file to locate challenges instead of walking the archive tree. The index is navigation-only; authoritative facts live in the per-entity YAML files.

## Entity hierarchy

`Competition → Edition → Division (optional) → Round → Category → Challenge`

Category is a directory-level grouping within each round. The source's exact category label is retained in challenge metadata.

## External sources

`archives/repositories.yaml` records upstream repositories and archives. It is a source registry, not proof that the contents may be redistributed. Individual challenge records should retain their own provenance.
