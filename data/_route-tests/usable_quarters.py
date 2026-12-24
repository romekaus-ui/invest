#!/usr/bin/env python3
"""Count the quarters prereg/panel-tone-v2.md can actually test. Depth only.

A revenue quarter Q is usable at lag L when aggregate.py could emit `signal` for Q+L
(text-bearing reviews at or above the floor in Q+L and each of the five quarters before)
and revenue exists for Q and Q-4.

Review ids are counted, never estimated: a product's reviews sort by date, so the script
seeks to each quarter and reads ids until the quarter clears the floor. Ids are unioned
across products, so a pooled review counts once. Entries declare_group.py would refuse as
non-products are skipped. No review text is kept and no tone is read.

usable_quarters.py <slug>     one company -> usable-quarters/<slug>.json
usable_quarters.py --report   summary table from those files
"""
import csv
import datetime as dt
import gzip
import json
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "usable-quarters")
sys.path.insert(0, os.path.join(ROOT, ".claude/skills/review-tone-peer-group/scripts"))
sys.path.insert(0, HERE)
import declare_group as dg  # noqa: E402
from measure_widget_route import bv_key  # noqa: E402

FLOOR, READ_TO, TOPN = 30, 35, 40
API = "https://api.bazaarvoice.com/data/"
PANEL = {"bowflex": ["bowflex"], "simply-good-foods": ["questnutrition", "simplygoodfoods"],
         "elf-beauty": ["elfcosmetics"], "purple-innovation": ["purple"], "garmin": ["garmin"],
         "olaplex": ["olaplex"], "hamilton-beach": ["hamiltonbeach"], "wd-40": ["wd40"]}


def get(kind, params):
    url = API + kind + ".json?" + urllib.parse.urlencode(params)
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0",
                                                       "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=40) as z:
                b = z.read()
                if z.headers.get("Content-Encoding") == "gzip":
                    b = gzip.decompress(b)
            d = json.loads(b)
            if d.get("HasErrors"):
                raise RuntimeError(str(d.get("Errors"))[:200])
            return d
        except Exception:
            if k == 3:
                raise
            time.sleep(1.5 * (k + 1))


def qi(d):
    return d.year * 4 + (d.month - 1) // 3


def lab(i):
    return "%dQ%d" % (i // 4, i % 4 + 1)


class Product:
    def __init__(self, key, pid):
        self.key, self.pid, self.pages = key, pid, {}
        self.first = self.page(0)
        self.total = self.n

    def page(self, off):
        """100 (quarter, id) pairs from an offset, newest first."""
        off = off // 100 * 100
        if off not in self.pages:
            d = get("reviews", [("apiversion", "5.4"), ("passkey", self.key), ("Limit", 100),
                                ("Offset", off), ("Sort", "SubmissionTime:desc"),
                                ("Filter", "ProductId:" + self.pid),
                                ("Filter", "IsRatingsOnly:eq:false")])
            self.n = d.get("TotalResults") or 0
            rows = [(qi(dt.date.fromisoformat(r["SubmissionTime"][:10])), r["Id"],
                     bool((r.get("ReviewText") or "").strip())) for r in d["Results"]]
            if any(a[0] < b[0] for a, b in zip(rows, rows[1:])):
                raise RuntimeError("dates do not descend: %s" % self.pid)
            self.pages[off] = rows
        return self.pages[off]

    def ids_in(self, q, need):
        """Text-bearing ids dated in quarter q, reading on until `need` new ones."""
        lo, hi = 0, max(0, (self.total - 1) // 100)
        while lo < hi:
            m = (lo + hi) // 2
            p = self.page(m * 100)
            if p and p[-1][0] > q:
                lo = m + 1
            else:
                hi = m
        got = set()
        for k in range(lo, (self.total - 1) // 100 + 1):
            p = self.page(k * 100)
            got |= {i for a, i, t in p if a == q and t}
            if need(got) or not p or p[-1][0] < q:
                break
        return got


def revenue(slug):
    out = {}
    for r in csv.DictReader(open(os.path.join(ROOT, "data/panel-v2", slug, "fundamentals.csv"))):
        if r["revenue"]:
            a, b = (dt.date.fromisoformat(r[c]) for c in ("period_start", "period_end"))
            out[qi(a + (b - a) / 2)] = r["comparative_only"] == "True"
    return out


def run(slug):
    rev = revenue(slug)
    base = [q for q in sorted(rev) if q - 4 in rev]
    todo = {i for q in base for i in range(q - 5, q + 2)}
    ids, skipped, used = {q: set() for q in todo}, [], 0
    for client in PANEL[slug]:
        key = bv_key(client, "main_site")
        if not key:
            sys.exit("%s: no key" % client)
        prods = get("products", {"apiversion": "5.4", "passkey": key, "Limit": 100,
                                 "Sort": "TotalReviewCount:desc", "Stats": "Reviews"})["Results"]
        count = lambda p: (p.get("ReviewStatistics") or {}).get("TotalReviewCount") or 0
        seen = set()
        for p in sorted(prods, key=count, reverse=True)[:TOPN]:
            open_q = [q for q in todo if len(ids[q]) < READ_TO]
            if not open_q:
                break
            if dg._validate_product_subject({"name": p.get("Name"), "product_id": p["Id"]}, "p"):
                skipped.append(p["Id"])
                continue
            pr = Product(key, p["Id"])
            sig = (pr.total, tuple(r[1] for r in pr.first))
            if not pr.first or sig in seen:
                continue
            seen.add(sig)
            used += 1
            oldest = pr.page(pr.total - 1)[-1][0]
            for q in sorted(open_q, reverse=True):
                if oldest <= q <= pr.first[0][0]:
                    ids[q] |= pr.ids_in(q, lambda g, q=q: len(ids[q] | g) >= READ_TO)
    ok = {q for q in ids if len(ids[q]) >= FLOOR}
    usable = {str(L): [lab(q) for q in base if all(q + L - k in ok for k in range(6))]
              for L in (0, 1)}
    old = [lab(q) for q in base if all(q - k in ok for k in range(5))]
    os.makedirs(OUT, exist_ok=True)
    json.dump({"slug": slug, "measured_at": dt.date.today().isoformat(), "floor": FLOOR,
               "count_note": "counting stops at %d per quarter" % READ_TO,
               "revenue_through": lab(max(rev)), "revenue_quarters_with_comparator": len(base),
               "products_read": used, "non_products_skipped": skipped,
               "text_reviews": {lab(q): len(ids[q]) for q in sorted(ids)},
               "usable": usable, "usable_if_only_five_quarters_needed": old,
               "usable_L0_revenue_seen_only_as_comparative":
                   [lab(q) for q in base if lab(q) in usable["0"] and rev[q]]},
              open(os.path.join(OUT, slug + ".json"), "w"), indent=1)
    print(slug, "done")


def report():
    rows = [json.load(open(os.path.join(OUT, s + ".json"))) for s in PANEL]
    print("%-20s %4s %4s %4s %6s %6s  %s" % ("company", "old", "L=0", "L=1", "compar", "near", "L=0 span"))
    tot = [0] * 5
    for r in rows:
        u = r["usable"]
        v = [len(r["usable_if_only_five_quarters_needed"]), len(u["0"]), len(u["1"]),
             len(r["usable_L0_revenue_seen_only_as_comparative"]),
             sum(FLOOR <= n < READ_TO for n in r["text_reviews"].values())]
        tot = [a + b for a, b in zip(tot, v)]
        print("%-20s %4d %4d %4d %6d %6d  %s" % ((r["slug"],) + tuple(v) + (
            "%s..%s" % (u["0"][0], u["0"][-1]) if u["0"] else "-",)))
    print("%-20s %4d %4d %4d %6d %6d" % (("TOTAL",) + tuple(tot)))


if __name__ == "__main__":
    report() if sys.argv[1] == "--report" else run(sys.argv[1])
