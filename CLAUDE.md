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
- **WhoScored goes through ONE polite session (`<pkg>/ws_session.py`, the same file in every league repo, Dec 2026).** `scraper.whoscored_fetch_match` / `whoscored_search_match_id` reuse one Chrome (a fresh one every 10 match pages), a persistent profile in `~/.rsoccer/ws_chrome`, an off-screen real window (not headless), a 60–120 s pause before each page, and budgets of 8 match pages per run / 40 per day for all leagues together (`~/.rsoccer/ws_budget.json`). A Cloudflare page stops every league for 7 days (`WS_COOLDOWN_DAYS`, `~/.rsoccer/ws_block.json`), then ONE probe page decides: blocked = another 7 days, loaded = normal budget and `--redo-partial` catches up. Short cool-downs (6-48 h) retried too often and renewed the block (Dec 2026); a fresh empty profile was blocked too ("Attention Required" = a firewall block, not a check); matches are then saved from FotMob alone and `--redo-partial` completes them later. Ids come from the cache `<pkg>/whoscored_ids.json` (git-ignored) or ONE load of the competition page per run (~70 recent/upcoming matches). No calendar paging any more: it was the heaviest traffic and crashed tabs. `py -m <pkg>.ws_session` prints the state.
