"""Measure the three Beautiful Soup parsers the article can name: html.parser, lxml, html5lib.

Two real documents, small and large, parsed repeatedly with each parser for a median time,
plus the recovery behaviour on the two classic pieces of broken markup (an unclosed <p>
chain and misnested inline tags), where the three parsers genuinely disagree.

Writes results/parser_bench.json.
"""
import json
import pathlib
import statistics
import sys
import time

import requests
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
S = pathlib.Path(__file__).resolve().parent / "results"
S.mkdir(exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36"}

DOCS = {}
for name, url in [("catalogue page", "https://books.toscrape.com/catalogue/page-1.html"),
                  ("Wikipedia HTML article", "https://en.wikipedia.org/wiki/HTML")]:
    r = requests.get(url, headers=UA, timeout=30)
    r.raise_for_status()
    DOCS[name] = r.content
    print(f"{name}: {len(r.content):,} bytes from {url}")

PARSERS = ["html.parser", "lxml", "html5lib"]
REPS = 30
out = {"docs": {n: len(b) for n, b in DOCS.items()}, "reps": REPS, "times_ms": {}, "recovery": {}}

print(f"\nmedian parse time over {REPS} runs")
for doc_name, blob in DOCS.items():
    out["times_ms"][doc_name] = {}
    for p in PARSERS:
        BeautifulSoup(blob, p)  # warm-up, and a correctness canary
        times = []
        for _ in range(REPS):
            t0 = time.perf_counter()
            soup = BeautifulSoup(blob, p)
            times.append((time.perf_counter() - t0) * 1000)
        med = statistics.median(times)
        out["times_ms"][doc_name][p] = round(med, 1)
        links = len(soup.find_all("a"))
        print(f"  {doc_name:<24} {p:<12} {med:>8.1f} ms   ({links} <a> found)")

BROKEN = {
    "unclosed p chain": "<p>first<p>second<p>third",
    "misnested inline": "<b>bold <i>both</b> italic</i> plain",
}
print("\nrecovery on broken markup")
for label, frag in BROKEN.items():
    out["recovery"][label] = {"input": frag}
    print(f"  {label}: {frag!r}")
    for p in PARSERS:
        body = BeautifulSoup(frag, p)
        got = "".join(str(t) for t in (body.body.contents if body.body else body.contents))
        out["recovery"][label][p] = got
        print(f"    {p:<12} {got!r}")

(S / "parser_bench.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("\nsaved results/parser_bench.json")
