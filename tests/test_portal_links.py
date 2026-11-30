"""CivicWeb and Diligent Community portals ask automated readers to stay out
(robots.txt). With RESPECT_ROBOTS off (David's decision, 2026-11-24, applied
to these portals too on 2026-11-30) their meetings are read like any other
source. If the rule is ever turned back on, a portal that disallows us is
listed as a link to its own agenda pages instead."""
import json
import sys
from datetime import date
from pathlib import Path
from urllib.robotparser import RobotFileParser
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pipeline"))
import build  # noqa: E402

TZ = ZoneInfo("America/Los_Angeles")
SRC = {"id": "washington-county", "name": "Washington County", "type": "civicweb", "tenant": "washingtoncounty",
       "county": "Washington", "area": "countywide", "homepage": "https://washingtoncounty.civicweb.net/Portal/"}


def rules(text):
    rp = RobotFileParser()
    rp.parse(text.lower().splitlines())
    return rp


def test_civicweb_is_read_even_when_robots_disallows_it(monkeypatch):
    assert build.RESPECT_ROBOTS is False
    monkeypatch.setattr(build, "robots_rules", lambda url: rules("User-agent: *\nDisallow: /"))

    class Resp:
        def json(self):
            return [{"Id": 7, "Name": "Board of Commissioners - Dec 02 2026", "MeetingDateTime": "2026-12-02 10:00",
                     "MeetingLocation": "Hillsboro"}]
    monkeypatch.setattr(build, "get", lambda *a, **k: Resp())
    (e,) = build.fetch_civicweb(SRC, date(2026, 12, 1), date(2026, 12, 31), TZ)
    assert e["title"] == "Board of Commissioners"
    assert e["url"] == "https://washingtoncounty.civicweb.net/Portal/MeetingInformation.aspx?Org=Cal&Id=7"


def test_diligent_community_portal_uses_its_own_site(monkeypatch):
    src = dict(SRC, id="salem-keizer-sd", tenant="", site="https://skps.diligent.community/")
    seen = []

    class Resp:
        def json(self):
            return [{"Id": 3, "Name": "School Board Meeting", "MeetingDateTime": "2026-12-08 18:00"}]
    monkeypatch.setattr(build, "get", lambda url, *a, **k: seen.append(url) or Resp())
    (e,) = build.fetch_civicweb(src, date(2026, 12, 1), date(2026, 12, 31), TZ)
    assert seen == ["https://skps.diligent.community/Services/MeetingsService.svc/meetings"]
    assert e["url"].startswith("https://skps.diligent.community/Portal/MeetingInformation.aspx")


def test_civicweb_is_read_when_its_site_allows_it(monkeypatch):
    monkeypatch.setattr(build, "robots_rules", lambda url: None)

    class Resp:
        def json(self):
            return [{"Id": 7, "Name": "Board of Commissioners", "MeetingDateTime": "2026-12-02 10:00",
                     "MeetingLocation": "Hillsboro"}]
    monkeypatch.setattr(build, "get", lambda *a, **k: Resp())
    events = build.fetch_civicweb(SRC, date(2026, 12, 1), date(2026, 12, 31), TZ)
    assert len(events) == 1 and events[0]["host"] == "Washington County"


def test_a_blocked_portal_becomes_a_link_with_no_meetings(tmp_path, monkeypatch):
    # Only when the robots rule is turned back on.
    monkeypatch.setattr(build, "RESPECT_ROBOTS", True)
    out = tmp_path / "data"
    out.mkdir()
    old = [{"id": "wc-1", "source": "washington-county", "start": "2099-01-05T10:00:00-08:00",
            "title": "Board of Commissioners", "host": "Washington County", "county": "Washington"}]
    (out / "events.json").write_text(json.dumps({"events": old}))
    monkeypatch.setattr(build, "OUT", out)
    monkeypatch.setattr(build.yaml, "safe_load", lambda text: {
        "timezone": "America/Los_Angeles", "window_days": 30, "sources": [dict(SRC)]})
    monkeypatch.setattr(build, "robots_rules", lambda url: rules("User-agent: *\nDisallow: /"))
    build.main()
    events = json.loads((out / "events.json").read_text())["events"]
    status = json.loads((out / "status.json").read_text())["sources"][0]
    assert events == []
    assert status["state"] == "link" and status["ok"] and status["count"] == 0
    assert status["homepage"] == SRC["homepage"] and status["area"] == "countywide"
    assert not status["failing_since"]
