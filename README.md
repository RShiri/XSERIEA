# XSERIEA: Serie A data for RSoccer

The pipeline that collects and builds Serie A 2026/27 for [RSoccer](https://rshiri.github.io/RSoccer/seriea/), the one
site for all my competitions. This repository has no site of its own: RSoccer imports what `seriea_dashboard/` builds.

**In it:** 160 of 380 matches played, all 160 with events (24 December 2026).

| Folder or file | What it is |
|---|---|
| `seriea/` | the pipeline: fixtures (`build_schedule.py`), match events (`backfill.py`, `import_saved_pages.py`), assists and shot rules, a journal of the runs |
| `seriea/schedules/` | `SCHEDULE_<season>.json`: every fixture with its result |
| `seriea/matches/<season>/` | raw match files, about 2 MB each (git-ignored, kept on the computer that collects them) |
| `seriea_dashboard/` | the builders and what they write: season data, match pages, player and team pages |
| `seriea_update.py` | fixtures, then new matches, then every builder |
| `league.json` | names, colours and ids: FotMob 55, WhoScored tournament 5 |
| `xg_core/`, `xg_core_v3/`, `xgot_core/` | the shared models: expected goals, assists and goals on target |

## Where the data comes from

* **FotMob** (league 55): fixtures, results, kick-off times, player photos.
* **WhoScored** ([Serie A](https://www.whoscored.com/Regions/108/Tournaments/5/Italy-Serie-A)): every event of a match, with its place on the pitch.
* When WhoScored does not answer, a match is saved from FotMob alone, marked as partial, and completed on a later run.

## Tests

```
pip install numpy pandas pytest
python -m pytest -q tests
```

40 tests of the assist and shot rules, the builders, the table order (level clubs go by their own games) and the reader of saved pages. They need no raw match files and run on GitHub on every push to
`main` and every pull request.

## Run it

```
py seriea_update.py --no-scrape     # rebuild from what is on disk
py seriea/weekly_update.py          # everything, then commit and push
```

Nothing is scheduled in this repository. RSoccer's updater (`tools/sync_all.py`) runs `seriea/weekly_update.py` when a match is
over and not collected yet, then imports and publishes.
