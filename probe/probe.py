"""Temporary, branch-only: read every outside link once and record what it
returns (status, where it lands, title, a short text sample, spam/bot-check
flags). Respects robots.txt and skips pages behind a bot check."""
import csv, html, json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
import requests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "pipeline"))
import checks  # noqa: E402
UA = checks.UA
SPAM = re.compile(r"\b(casino|slot gacor|gacor|togel|judi|situs slot|viagra|cialis|sportsbook|betting|poker online|payday loan|escort)\b", re.I)
BOT = re.compile(r"(just a moment\.\.\.|cf-challenge|challenge-platform|captcha|are you a robot|access denied|attention required)", re.I)

def all_urls():
    urls = set(checks.site_links())
    def walk(x):
        if isinstance(x, dict):
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
        elif isinstance(x, str) and x.startswith("http"):
            urls.add(x)
    walk(json.loads((ROOT / "site/data/local.json").read_text()))
    for line in (ROOT / "probe/candidates.txt").read_text().split():
        if line.startswith("http"): urls.add(line.strip())
    return sorted(urls)

_robots = {}
def allowed(url):
    p = urlsplit(url)
    key = f"{p.scheme}://{p.netloc}"
    if key not in _robots:
        rp = RobotFileParser()
        try:
            r = requests.get(key + "/robots.txt", headers={"User-Agent": UA}, timeout=15)
            if r.status_code >= 400:
                rp.parse([])
            else:
                rp.parse(r.text.splitlines())
        except Exception:
            rp.parse([])
        _robots[key] = rp
    return _robots[key].can_fetch(UA, url)

def text_of(body):
    body = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", body)
    t = re.sub(r"(?s)<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()

def probe(url):
    row = {"url": url, "status": "", "final": "", "flag": "", "title": "", "sample": "", "spam": ""}
    try:
        if not allowed(url):
            row["flag"] = "robots"; return row
        r = requests.get(url, headers={"User-Agent": UA}, timeout=25, allow_redirects=True)
        row["status"] = r.status_code
        row["final"] = r.url
        ctype = r.headers.get("content-type", "")
        if "html" in ctype or not ctype:
            body = r.text[:600000]
            m = re.search(r"(?is)<title[^>]*>(.*?)</title>", body)
            row["title"] = re.sub(r"\s+", " ", html.unescape(m.group(1))).strip()[:150] if m else ""
            t = text_of(body)
            row["sample"] = t[:500]
            hits = sorted(set(h.lower() for h in SPAM.findall(t)))
            row["spam"] = ",".join(hits)
            if r.status_code in (403, 429, 503) and BOT.search(body[:20000]):
                row["flag"] = "botcheck"
            if re.search(r"\binactive\b", t, re.I): row["flag"] = (row["flag"] + " inactive").strip()
        else:
            row["title"] = ctype[:60]
    except Exception as exc:
        row["flag"] = "error:" + type(exc).__name__
    return row

if __name__ == "__main__":
    urls = all_urls()
    with ThreadPoolExecutor(max_workers=10) as pool:
        rows = list(pool.map(probe, urls))
    out = ROOT / "probe/results.tsv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        for r in rows:
            w.writerow({k: str(v).replace("\t", " ").replace("\n", " ") for k, v in r.items()})
    print(len(rows), "links read")
