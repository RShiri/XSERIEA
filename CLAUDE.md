# CLAUDE.md — XSERIEA

Serie A data source for RSoccer (see README.md). RSoccer (`Desktop\RSoccer`) is the only site: front-end changes go
there (`RSoccer/site/`), never here. Its `tools/sync_all.py` runs `seriea/weekly_update.py` and imports
`seriea_dashboard/` into `RSoccer/seriea/`.

- Split out of `RSoccer/pipeline/` on 2026-12-08, same layout as XLALIGA / XEPL / XUCL.
- `league.json` here is a copy of `RSoccer/leagues/seriea/league.json` (league.py reads it); change both.
- `seriea/weekly_update.py` = build_schedule + `backfill.py --redo-partial`, the SAME calendar route as XEPL/XLALIGA
  (it found 30 EPL ids on 2026-12-08). The id range scan (`seriea/scrape_range.py`, `seriea_update.py`) gave only
  "nodata" and stays as a manual fallback. When WhoScored answers with a Cloudflare page (heavy scraping day),
  backfill saves the match from FotMob alone ("partial", goals + FotMob shots) and the next run retries it.
- Raw `seriea/matches/` is git-ignored. No `.env` in git. No force-push.
- Template for the next leagues (Bundesliga, Ligue 1): RSoccer `tools/new_league.py` copies this repo.
