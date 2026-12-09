"""import_saved_pages: a page saved by hand (plain HTML or quoted-printable .mhtml) is read and
matched to the right fixture by both clubs and the date; a wrong date is refused.

Run: py -m pytest -q tests
"""
import json
import os
import quopri
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from seriea.import_saved_pages import find_fixture, read_page  # noqa: E402
from seriea.scrape_whoscored import extract_mcd, load_schedule  # noqa: E402

MCD = {"home": {"name": "Inter", "scores": {"fulltime": "4"}},
       "away": {"name": "Monza", "scores": {"fulltime": "1"}},
       "startTime": "2026-08-22T18:30:00", "events": [{"id": 1}], "score": "4 : 1"}


def _html(mcd):
    return ("<script>var args = { matchId: 1, matchCentreData: " + json.dumps(mcd) +
            ", matchCentreEventTypeJson: {} };</script>")


def test_html_and_mhtml(tmp_path):
    a = tmp_path / "a.html"
    a.write_text(_html(MCD), encoding="utf-8")
    b = tmp_path / "b.mhtml"
    b.write_bytes(b"Content-Transfer-Encoding: quoted-printable\n\n" + quopri.encodestring(_html(MCD).encode()))
    for p in (a, b):
        mcd = extract_mcd(read_page(p))
        assert mcd and mcd["events"]
        f = find_fixture(mcd, load_schedule("2026-27"))
        assert f and f["home"] == "Inter" and f.get("matchday") == 1


def test_wrong_date_is_refused():
    mcd = dict(MCD, startTime="2025-08-22T18:30:00")
    assert find_fixture(mcd, load_schedule("2026-27")) is None
