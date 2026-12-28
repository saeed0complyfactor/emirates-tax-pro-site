"""Opens every link in the laws library (network): python -X utf8 check_laws.py [host or text in the URL] (exit 1 on any problem).
uaelegislation.gov.ae refuses scripts (403), so those links are listed for checking in a browser."""
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote, urlsplit

import laws

OFFICIAL = (".gov.ae",)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/140 Safari/537.36"}


def check(job):
    doc, lang, url = job
    if not urlsplit(url).hostname.endswith(OFFICIAL) or urlsplit(url).scheme != "https":
        return doc, lang, url, "not an official https site"
    err = ""
    if "mof.gov.ae" in url:
        time.sleep(6)  # it blocks the whole connection for minutes when asked too fast
    for _ in range(2):
        try:
            req = urllib.request.Request(quote(url, safe=":/?&=%#+,;@()~!*'"), headers=UA)
            with urllib.request.urlopen(req, timeout=20) as r:
                head = r.read(1024)
            pdf = ".pdf" in url.lower()
            return doc, lang, url, "" if not pdf or b"%PDF" in head else "not a PDF"
        except Exception as e:
            err = str(e)
            time.sleep(4)  # mof.gov.ae resets connections when asked too fast
    return doc, lang, url, err


jobs = [(d["id"], k, d[k]) for d in laws.load() for k in ("url_en", "url_ar") if d[k] and all(a in d[k] for a in sys.argv[1:2])]
browser = [j for j in jobs if "uaelegislation.gov.ae" in j[2]]
jobs = [j for j in jobs if j not in browser]
with ThreadPoolExecutor(3) as ex:
    bad = [r for r in ex.map(check, jobs) if r[3]]
print(len(jobs), "links;", "OK" if not bad else f"{len(bad)} problems")
if browser:
    print("check in a browser:", *sorted({j[2] for j in browser}), sep="\n  ")
for r in bad:
    print(*r, sep=" | ")
sys.exit(bool(bad))
