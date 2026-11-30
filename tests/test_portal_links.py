"""CivicWeb and Diligent Community portals ask automated readers to stay out
(robots.txt). Their meetings are not copied; the nightly run lists them as
links to their own agenda pages instead, even with RESPECT_ROBOTS off."""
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


def test_civicweb_honors_robots_even_with_the_global_rule_off(monkeypatch):
    assert build.RESPECT_ROBOTS is False
    monkeypatch.setattr(build, "robots_rules", lambda url: rules("User-agent: *\nDisallow: /"))
    monkeypatch.setattr(build, "get", lambda *a, **k: (_ for _ in ()).throw(AssertionError("fetched anyway")))
    try:
        build.fetch_civicweb(SRC, date(2026, 12, 1), date(2026, 12, 31), TZ)
    except build.RobotsBlocked:
        pass
    else:
        raise AssertionError("expected RobotsBlocked")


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
