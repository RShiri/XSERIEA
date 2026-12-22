# PROGRESS — XSERIEA

Running log of the Serie A pipeline: every scrape, every platform change, and the
lessons behind both. Newest entries first in each section. Rows under **Scrape log** are
appended automatically by `seriea/progress_log.py` (called from `run_match.py`,
`scrape_whoscored.py`, `backfill.py` and the dashboard's Scraper button) — write the
Platform and Lessons sections by hand, or with:

```
py seriea/progress_log.py platform "what changed"
py seriea/progress_log.py lesson --worked "what to keep doing"
py seriea/progress_log.py lesson --failed "what not to repeat"
```

## Platform updates & changes

<!-- progress:platform -->
- **2026-12-21** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 30s
- **2026-12-13** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 13344s
- **2026-12-13** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 397s
- **2026-12-12** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 420s
- **2026-12-12** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 322s
- **2026-12-12** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 368s
- **2026-12-11** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 63s
- **2026-12-08** — Weekly update (2026-27): schedule rc=0, backfill rc=0, pushed=True, took 1713s

## Lessons — what worked / what didn't

<!-- progress:lessons -->

## Scrape log

<!-- progress:scrapes -->
| When | Season | Trigger | Target | Result | Took | Notes |
|---|---|---|---|---|---|---|
| 2026-12-21 07:07 | 2026-27 | backfill.py | 0 match(es) | ⚠️ no data | 2s | — |
| 2026-12-13 20:15 | 2026-27 | backfill.py | 5 match(es) | ✅ 5 saved | 3h 03m | — |
| 2026-12-13 00:54 | 2026-27 | backfill.py | 4 match(es) | ✅ 4 saved | 5m 23s | — |
| 2026-12-12 22:09 | 2026-27 | backfill.py | 3 match(es) | ✅ 3 saved | 5m 57s | — |
| 2026-12-12 19:08 | 2026-27 | backfill.py | 2 match(es) | ✅ 2 saved | 4m 16s | — |
| 2026-12-12 11:48 | 2026-27 | backfill.py | 1 match(es) | ✅ 1 saved | 3m 55s | — |
| 2026-12-11 21:49 | 2026-27 | backfill.py | 0 match(es) | ⚠️ no data | 5s | — |
| 2026-12-08 22:01 | 2026-27 | backfill.py | 138 match(es) | ✅ 138 saved | 27m 58s | — |
| 2026-12-08 20:32 | 2026-27 | backfill.py | matchday 14 · 2 match(es) | ✅ 2 saved | 2m 03s | — |
| 2026-12-08 19:10 | 2026-27 | scrape_whoscored.py | WhoScored ids 1980953,1980956,1980959 | ⚠️ 1 saved, 2 failed | 59s | — |
| 2026-12-08 19:09 | 2026-27 | scrape_whoscored.py | WhoScored ids 1980610 | ⚠️ 1 failed | 27s | — |
| 2026-12-08 19:00 | 2026-27 | scrape_whoscored.py | WhoScored ids 1980600,1980601,1980602,1980603,1980604,1980605,1980606,1980607,1980608,1980609,1980610,1980611,1980612,1980613,1980614,1980615,1980616,1980617,1980618,1980619,1980620,1980621,1980622,1980623,1980624 | ⚠️ 25 failed | 9m 00s | — |
| 2026-12-08 18:51 | 2026-27 | scrape_whoscored.py | WhoScored ids 1980951,1980953,1980700 | ⚠️ 1 saved, 2 failed | 57s | — |
