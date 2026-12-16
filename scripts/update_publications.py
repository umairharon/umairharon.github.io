#!/usr/bin/env python3
"""Refresh data/publications.json from the Google Scholar profile.

Run by .github/workflows/jekyll-gh-pages.yml every week (and on every push).
Manual extras per paper (figure, links, highlight, short venue) live in
data/pub_overrides.json, keyed by the Scholar citation id; they are merged in
and never overwritten by this script.

The raw Scholar list is cached in data/scholar_raw.json. If Scholar cannot be
reached (it often blocks cloud servers), the cache is used instead, so the site
never loses its publication list and override edits still apply.

Usage:
    python scripts/update_publications.py            # fetch from Scholar
    python scripts/update_publications.py page.html  # parse a saved page
"""
import html
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = "F0oIOJQAAAAJ"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "publications.json"
OVERRIDES = ROOT / "data" / "pub_overrides.json"
RAW = ROOT / "data" / "scholar_raw.json"
URL = ("https://scholar.google.com/citations?user={u}&hl=en"
       "&cstart={start}&pagesize=100&sortby=pubdate")
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

ROW = re.compile(r'<tr class="gsc_a_tr">(.*?)</tr>', re.S)
TITLE = re.compile(r'<a href="([^"]*citation_for_view=([^"&]+))[^"]*"\s+class="gsc_a_at">(.*?)</a>', re.S)
GRAY = re.compile(r'<div class="gs_gray">(.*?)</div>', re.S)
CITES = re.compile(r'class="gsc_a_ac[^"]*"[^>]*>(\d*)</a>')
YEAR = re.compile(r'class="gsc_a_h gsc_a_hc[^"]*">(\d{4})?</span>')
STATS = re.compile(r'<td class="gsc_rsb_std">(\d+)</td>')


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def fetch(start):
    req = urllib.request.Request(URL.format(u=USER, start=start),
                                 headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def parse(page):
    pubs = []
    for row in ROW.findall(page):
        t = TITLE.search(row)
        if not t:
            continue
        grays = [text(g) for g in GRAY.findall(row)]
        authors = grays[0] if grays else ""
        venue = grays[1] if len(grays) > 1 else ""
        venue = re.sub(r",\s*\d{4}$", "", venue).strip()
        c = CITES.search(row)
        y = YEAR.search(row)
        pubs.append({
            "id": t.group(2),
            "title": text(t.group(3)),
            "authors": authors,
            "venue": venue,
            "year": int(y.group(1)) if y and y.group(1) else None,
            "citations": int(c.group(1)) if c and c.group(1) else 0,
            "scholar": "https://scholar.google.com" + html.unescape(t.group(1)),
        })
    stats = [int(x) for x in STATS.findall(page)]
    return pubs, stats


def main():
    pages = []
    if len(sys.argv) > 1:
        pages.append(Path(sys.argv[1]).read_text(encoding="utf-8"))
    else:
        start = 0
        while True:
            try:
                page = fetch(start)
            except Exception as e:  # network error, 429, captcha...
                print(f"Scholar fetch failed: {e}")
                break
            pages.append(page)
            if 'id="gsc_bpf_more"' not in page or "disabled" in page.split('id="gsc_bpf_more"')[1][:200]:
                break
            start += 100
            time.sleep(3)

    pubs, stats = [], []
    for p in pages:
        got, st = parse(p)
        pubs += got
        stats = stats or st

    if pubs:
        RAW.write_text(json.dumps({"pubs": pubs, "stats": stats}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    elif RAW.exists():
        print("Scholar unavailable; rebuilding from the cached data/scholar_raw.json")
        cached = json.loads(RAW.read_text(encoding="utf-8"))
        pubs, stats = cached["pubs"], cached["stats"]
    else:
        print("No publications parsed and no cache; keeping existing data/publications.json")
        return 0

    overrides = json.loads(OVERRIDES.read_text(encoding="utf-8")) if OVERRIDES.exists() else {}
    for p in pubs:
        p.update(overrides.get(p["id"], {}))

    # Fold preprint/duplicate entries into their published version.
    by_id = {p["id"]: p for p in pubs}
    for p in pubs:
        target = by_id.get(p.get("duplicate_of"))
        if target:
            target["citations"] = target.get("citations", 0) + p.get("citations", 0)
    pubs = [p for p in pubs if p.get("duplicate_of") not in by_id]
    pubs.sort(key=lambda p: (p.get("year") or 0), reverse=True)

    data = {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "profile": f"https://scholar.google.com/citations?user={USER}",
        "stats": {"citations": stats[0], "h_index": stats[2], "i10_index": stats[4]} if len(stats) >= 6 else {},
        "publications": pubs,
    }
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(pubs)} publications to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
