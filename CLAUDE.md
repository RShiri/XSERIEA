# CLAUDE.md — XSERIEA

Serie A data source for RSoccer (see README.md). RSoccer (`Desktop\RSoccer`) is the only site: front-end changes go
there (`RSoccer/site/`), never here. Its `tools/sync_all.py` runs `seriea/weekly_update.py` and imports
`seriea_dashboard/` into `RSoccer/seriea/`.

- Split out of `RSoccer/pipeline/` on 2026-12-08, same layout as XLALIGA / XEPL / XUCL.
- `league.json` here is a copy of `RSoccer/leagues/seriea/league.json` (league.py reads it); change both.
- WhoScored ids are found by range scan (`seriea/scrape_range.py`, state `seriea/ws_range_<season>.json`), not by
  paging the fixtures calendar (403). `scrape_range.py` kills only its own chromedrivers, never `taskkill /IM`.
- Raw `seriea/matches/` is git-ignored. No `.env` in git. No force-push.
- Template for the next leagues (Bundesliga, Ligue 1): RSoccer `tools/new_league.py` copies this repo.
