# Teacher Rulebook Assistant

An assistant for Norwegian teachers that will answer questions about the curriculum and always show its source.

**Status:** week 1 is done. The data pipeline works. Search and answers come next.

## How it works

```mermaid
flowchart LR
  A[Udir Grep API] --> B[fetch_sources.py]
  B --> C[Landing: raw files]
  C --> D[ungdomsskole.py]
  D --> E[Clean file, grades 8 to 10]
  C --> F[manifest.py]
  F --> G[Databricks volume]
  C --> G
```

- **Landing** keeps every file as Udir sent it. Nothing is changed or deleted there.
- **The manifest** has one line per file, with its address, size and checksum.
- **The clean file** has the grade, the code and the Bokmål text of each competence aim.

## Run it

You need [uv](https://docs.astral.sh/uv/) and an API key from Udir, saved in `.env` as `GREP_API_KEY=...`

```bash
uv sync
uv run --env-file .env python -m rulebook.fetch_sources
uv run python -m rulebook.manifest
uv run python -m rulebook.ungdomsskole
uv run pytest
```

## Sources

Mathematics curriculum MAT01-06 from Udir.
Inneholder data under NLOD, tilgjengeliggjort på data.udir.no.

The repo holds only code. The downloaded files are not included.
