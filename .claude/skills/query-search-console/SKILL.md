---
name: query-search-console
description: Answer questions about Thalyn Diamond's Google Search traffic (clicks, impressions, CTR, position by query, page, date, country, device) from the Search Console API. Use when the user says "/query-search-console <question>", or asks how thalyndiamond.com does in Google search, which searches bring visitors, or what changed in search traffic.
---

# Thalyn Diamond - Query Search Console

Read-only. Property `sc-domain:thalyndiamond.com`, through service account
`gsc-reader@locally-events.iam.gserviceaccount.com` (Restricted access). The account lives in the
`locally-events` GCP project and is shared with the locally project, so the key paths say "locally".

## Key

`query.py` reads the key from `~/.config/locally/gsc-key.json`. If that file is missing, it creates
it from 1Password (`op://Private/locally gsc-reader key/gsc-key.json`, mode 600). If `op` is
not signed in, ask the user to run `! eval $(op signin)` and stop.

## Query

```bash
uv run .claude/skills/query-search-console/query.py START END [-d DIMS] [-n LIMIT] [-f DIM:OP:VALUE]...
```

- `START`, `END`: `YYYY-MM-DD`, both included.
- `-d`: comma list of `query`, `page`, `date`, `country`, `device`. Default `query`. Empty (`-d ""`) gives totals.
- `-n`: row limit, default 25, sorted by clicks.
- `-f`: filter, repeatable (AND). Operators: `equals`, `contains`, `notContains`, `includingRegex`.
  Example: `-f page:contains:/products/`.

Output is TSV: dimensions, then clicks, impressions, ctr, position.

## Steps

1. Turn the question into date ranges. Data is 2-3 days behind: for "last 28 days" end 3 days
   before today. "Last month" = the previous calendar month; compare it to the month before.
2. Run the queries the question needs, usually: totals for each range, then top queries and
   top pages. Use `-d date` for a trend. Run independent queries in parallel.
3. Answer briefly: the numbers, the main changes, and anything worth acting on (high
   impressions with no clicks, a page losing position). Small numbers are noisy - say so.

## Notes

- Clicks and impressions are anonymized below a threshold: query rows don't add up to the totals.
- Data goes back at most about 16 months. Days before that show zeros.
