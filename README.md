# XSERIEA — Serie A data source for RSoccer

Scrapes and builds Serie A (2026/27) for **RSoccer** (https://rshiri.github.io/RSoccer/, repo RShiri/RSoccer),
the one site for every competition. This repo has no site of its own: RSoccer imports `seriea_dashboard/`.

Same shape as XLALIGA / XEPL / XUCL:

| Folder / file | What it is |
|---|---|
| `seriea/` | the pipeline: FotMob fixtures (`build_schedule.py`), WhoScored scrape (`scrape_range.py`), xG, journal |
| `seriea/schedules/` | `SCHEDULE_<season>.json`, fixtures + results (tracked) |
| `seriea/matches/<season>/` | raw scrapes, ~2 MB each (git-ignored, local only) |
| `seriea_dashboard/` | builders + their output (data, matches_detail, player_lab, team_pages, ...) |
| `seriea_update.py` | fixtures → scrape new ids → every builder |
| `seriea/weekly_update.py` | `seriea_update.py`, then commit + push this repo |
| `league.json` | the competition's config (names, colours, FotMob id 55, WhoScored URL) |
| `xg_core/` ... | the shared calibrated xG / xA / xGOT models |

Nothing here is scheduled on its own: RSoccer's single task (`\RSoccer\RSoccer_Update`,
`tools/sync_all.py --auto`) runs `seriea/weekly_update.py` when a Serie A match is due, then imports and publishes.

```
py seriea_update.py --no-scrape     # rebuild from what is on disk
py seriea/weekly_update.py          # full update + push
```
