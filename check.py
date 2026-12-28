"""Checks on the built site: python build.py && python -X utf8 check.py (exit 1 on any problem)."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).parent / "site"
DOMAIN = "https://emiratestaxpro.ae"
BANNED = re.compile(r"saudi|riyadh|solvefortax|we file (it|them|your|for)|we represent you|guaranteed|FTA[- ]approved", re.I)
bad, titles, pages = [], defaultdict(list), {}

for f in sorted(OUT.rglob("index.html")):
    rel = f.parent.relative_to(OUT).as_posix()
    url = "/" if rel == "." else f"/{rel}/"
    pages[url] = f.read_text(encoding="utf-8")

for url, t in pages.items():
    def need(ok, msg):
        if not ok:
            bad.append(f"{url}: {msg}")
    title = re.search(r"<title>(.*?)</title>", t)[1]
    desc = re.search(r'<meta name="description" content="(.*?)"', t)[1]
    titles[title].append(url)
    need(desc, "no description")
    need(len(re.findall(r"<h1", t)) == 1, "needs exactly one h1")
    need(f'<link rel="canonical" href="{DOMAIN}{url}"' in t, "canonical is not itself")
    alts = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', t))
    if alts:
        need({"en", "ar", "ru", "x-default"} <= set(alts), f"hreflang set {sorted(alts)}")
        for h in alts.values():
            need(h.replace(DOMAIN, "") in pages, f"hreflang target missing {h}")
    else:
        need(False, "no hreflang")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(block)
        except ValueError as e:
            need(False, f"bad JSON-LD {e}")
    hit = BANNED.search(re.sub(r"<[^>]+>", " ", t))
    need(not hit, f"banned wording: {hit and hit[0]}")
    need("@/" not in re.sub(r"[\w.]+@", "", t), "unresolved @/ link")

for title, urls in titles.items():
    if len(urls) > 1:
        bad.append(f"duplicate title {title!r}: {urls}")
sm = re.findall(r"<loc>(.*?)</loc>", (OUT / "sitemap.xml").read_text(encoding="utf-8"))
if {s.replace(DOMAIN, "") for s in sm} != set(pages):
    bad.append(f"sitemap differs from pages: {sorted({s.replace(DOMAIN, '') for s in sm} ^ set(pages))}")

print(len(pages), "pages;", "OK" if not bad else f"{len(bad)} problems")
print("\n".join(bad))
sys.exit(bool(bad))
