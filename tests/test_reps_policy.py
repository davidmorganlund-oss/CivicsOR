"""The My Reps page loads each district map as a script (JSONP), so the
page's Content-Security-Policy must allow every map host that
site/districts.js and site/reps.js ask. A host missing from script-src
makes the browser refuse the map silently, which unit tests of the readers
can't see (the Multnomah commissioner map, December 2026)."""
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"


def script_src(page):
    text = (SITE / page).read_text(encoding="utf-8")
    m = re.search(r"script-src([^;]*);", text)
    assert m, f"{page} has no script-src"
    return set(re.findall(r"https://[^\s;\"']+", m.group(1)))


def map_hosts():
    hosts = set()
    for name in ("districts.js", "reps.js"):
        text = (SITE / name).read_text(encoding="utf-8")
        # A map or geocoder the page asks as a script: an ArcGIS REST
        # endpoint or the Census geocoder. Plain links don't count.
        for host, path in re.findall(r"'(https://[^'/]+)(/[^']*)'", text):
            if "/rest/services/" in path or "/geocoder/" in path:
                hosts.add(host)
    return hosts


def test_reps_pages_allow_every_map_host():
    hosts = map_hosts()
    assert "https://services5.arcgis.com" in hosts
    for page in ("reps.html", "es/reps.html"):
        allowed = script_src(page)
        missing = sorted(h for h in hosts if h not in allowed)
        assert not missing, f"{page} script-src is missing {missing}"
