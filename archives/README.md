# Upstream archive sources

This directory tracks external repositories, archives, and attachments that may
contain competition or challenge materials.

A source registry entry does not mean its content has been imported, verified, or authorized for redistribution. Each imported challenge must still record its own provenance and licensing status.

## Contents

- `repositories.yaml` — registry of upstream repositories and archives
  (`schema_version` and `repositories`). Each item copies `templates/archive.yaml`
  and matches `schemas/archive.schema.json`.
- `attachments.yaml` — canonical record of challenge attachments hosted outside
  the git tree (Google Drive, MEGA, SharePoint, iCloud, and others). Each entry
  carries a binary `status` (`available` or `missing`), the canonical challenge
  path(s), the host, the URLs, an optional size, and a note. Matches
  `schemas/attachments.schema.json`.

  This file was built once from the personal `missing.txt` notes by
  `tools/extract_attachments.py`. It is the single canonical attachment record
  going forward: add or edit entries directly here, and do not re-parse
  `missing.txt`.
