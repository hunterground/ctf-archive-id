# Architecture

## Design goals

- Preserve actual challenge materials, not only links.
- Keep the archive independent of any CTF platform or runtime.
- Make the directory tree understandable without specialized tooling.
- Keep metadata machine-readable and stable.
- Preserve provenance and licensing information.
- Support competitions with and without divisions.

## Repository as source of truth

Competition records, metadata, and authorized challenge materials live in Git. The `index/` directory holds the generated discovery index, `index/index.json`, which is reproducible from source metadata by `tools/index.py` and committed by a GitHub Action.

## Discovery layer

`index/index.json` is the machine-readable navigation summary of the archive. It maps `Competition → Edition → Division (optional) → Round → Challenge`, and every entity carries its filesystem `path`. Consumers such as `tools/fetch.py` read this single file to locate challenges instead of walking the archive tree. The index is navigation-only; authoritative facts live in the per-entity YAML files.

## Entity hierarchy

`Competition → Edition → Division (optional) → Round → Category → Challenge`

Category is a directory-level grouping within each round. The source's exact category label is retained in challenge metadata.

## External sources

`archives/repositories.yaml` records upstream repositories and archives. It is a source registry, not proof that the contents may be redistributed. Individual challenge records should retain their own provenance.
