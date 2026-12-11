# Media project read-only adapter

This small adapter exists only because the shared control center does not yet enforce a separate media-project boundary.

## Scope

- Root: `projects/sasan_mehregan_media/`
- Operations: list, read and search UTF-8 text files only.
- Allowed extensions: Markdown, text, JSON, YAML, CSV, TOML and Python.
- Limits: 256 KiB per file, 300 files per scan, 50 search matches.
- Denies: absolute paths, parent traversal, hidden paths, symlinks, credentials/secrets/token-named files and non-allowlisted file types.
- No write, delete, publish, payment, workflow dispatch, shell, network or credential-reading capability.

## Run locally

From the repository root:

```bash
python projects/sasan_mehregan_media/runtime/media_scope.py list
python projects/sasan_mehregan_media/runtime/media_scope.py read --path README.md
python projects/sasan_mehregan_media/runtime/media_scope.py search --query "حقوق محتوا"
```

The adapter is not yet connected to Bale, Activepieces or Instagram. It is a read-only boundary primitive; no production workflow should call it until its tests pass and the owner reviews the branch.
