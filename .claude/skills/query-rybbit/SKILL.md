---
name: query-rybbit
description: Answer questions about what visitors do on thalyndiamond.com (sessions, channels, pages, referrers, countries, devices, LINE and other outbound clicks) from the Rybbit API. Use when the user says "/query-rybbit <question>", asks about site traffic, visitor behaviour or leads, or, together with query-search-console, asks what to improve for SEO.
---

# Thalyn Diamond - Query Rybbit

Read-only. Site `fde6cbdf5dac` on `a.fireworkwebdesign.com`. `query.py` reads the key from
`$RYBBIT_API_KEY` (set in `~/.zshrc.local`). If it is missing, tell the user and stop.
This repo is public: never write the key to a file here.

## Query

```bash
uv run .claude/skills/query-rybbit/query.py START END [-d DIM] [-n LIMIT] [-f DIM:TYPE:VALUE]...
```

- `START`, `END`: `YYYY-MM-DD`, both included, Bangkok time.
- `-d`: one of `channel`, `referrer`, `pathname`, `entry_page`, `exit_page`, `country`, `city`,
  `device_type`, `utm_source`. `outbound` lists clicked external links. Leave out for totals.
- `-n`: row limit, default 25.
- `-f`: filter, repeatable (AND). Types: `equals`, `not_equals`, `contains`, `not_contains`,
  `starts_with`, `regex`. Example: `-f "channel:equals:Organic Search"`.

Output is TSV. `count` is sessions, except in `outbound`, where it is clicks.
`session_duration` is in seconds.

## Use with Search Console

- `query-search-console` shows what happens before the click: queries, impressions, position.
- Rybbit shows what happens after it: pages seen, bounce rate, LINE clicks.
- For an SEO question, use the same dates in both and join on the landing page
  (`-d page` there, `-d entry_page -f "channel:equals:Organic Search"` here).
- Clicks and sessions are counted differently, so expect them to be close, not equal.

## Notes

- LINE clicks (`line.me` in `outbound`) are the nearest measure of leads. There are no goals or custom events.
- Data starts in January 2026. Earlier days show zeros.
- Numbers are small and noisy. Say so.
