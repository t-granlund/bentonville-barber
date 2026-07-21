# Bentonville Barber Company — Dolt Content Database

This directory contains a local [Dolt](https://www.dolthub.com/) database used as the single source of truth for the static website mock-up's content, goals, and acceptance criteria.

## Why Dolt here?

Even though the deployed mock-up is purely static HTML/CSS/JS, a local Dolt database is useful because:

1. **Version-controlled content** — content, goals, and acceptance criteria live in tables and can be branched, diffed, and rolled back.
2. **Single source of truth** — copywriters and planners update rows; implementation agents export to JSON/CSV or read directly from SQL.
3. **Lightweight** — Dolt runs locally with no cloud dependency, matching the static-site constraint.
4. **Same-day demo friendly** — the schema and seed files are plain SQL; if Dolt is not installed, the files are still readable and editable by hand.

## Tables

| Table | Purpose |
|-------|---------|
| `goals` | Project goals and priorities. |
| `judges` | Acceptance criteria / fitness functions for implementation and QA. |
| `content` | Key-value content used across pages (business info, services, team, reviews). |
| `assets` | Image/font/data inventory with status and local paths. |

## Setup

Requires the [Dolt CLI](https://docs.dolthub.com/introduction/installation).

```bash
cd /Users/tygranlund/dev/Bentonville\ Barbershop\ website\ mock-up/dolt
dolt init
dolt sql < schema.sql
dolt sql < seed.sql
dolt add .
dolt commit -m "Initial content database with goals, judges, content, and assets"
```

## Useful queries

```bash
# List all goals ordered by priority
dolt sql -q "SELECT * FROM goals ORDER BY FIELD(priority,'critical','high','medium','low')"

# List all judges (acceptance criteria)
dolt sql -q "SELECT name, criterion_type, threshold, status FROM judges ORDER BY criterion_type"

# Export services as JSON for the static site
dolt sql -q "SELECT value FROM content WHERE section='services'" -r json

# Show assets still needed
dolt sql -q "SELECT filename, usage, status FROM assets WHERE status != 'final'"
```

## Generating static content

Implementation agents can export tables to JSON and consume them in the static site:

```bash
dolt sql -q "SELECT key_name, value FROM content WHERE section='services'" -r json > ../data/services.json
```

If Dolt is not installed, the same data is available in `seed.sql` and can be hand-edited or parsed into JSON/CSV.
