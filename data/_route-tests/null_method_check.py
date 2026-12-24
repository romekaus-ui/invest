#!/usr/bin/env python3
"""Compare two chance methods for prereg/panel-tone-v2.md using SYNTHETIC tone.

Reported revenue surprises are real; every tone series here is random and unrelated to
them, so a sound 5% test should call about 5% of runs significant. Reads no review and
no score. Standard library only.  null_method_check.py [runs]
"""
import csv
import datetime as dt
import json
import os
import random
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
PANEL = ["bowflex", "elf-beauty", "simply-good-foods", "purple-innovation", "garmin",
         "olaplex", "hamilton-beach"]
REPS = 399
mean = lambda v: sum(v) / len(v)
dot = lambda a, b: sum(x * y for x, y in zip(a, b))


def load():
    qi = lambda d: d.year * 4 + (d.month - 1) // 3
    qs, ys = [], []
    for s in PANEL:
        rev = {}
        for r in csv.DictReader(open(os.path.join(HERE, "..", "panel-v2", s, "fundamentals.csv"))):
            if r["revenue"]:
                a, b = (dt.date.fromisoformat(r[c]) for c in ("period_start", "period_end"))
                rev[qi(a + (b - a) / 2)] = float(r["revenue"])
        u = json.load(open(os.path.join(HERE, "usable-quarters", s + ".json")))["usable"]["0"]
        u = [int(q[:4]) * 4 + int(q[5]) - 1 for q in u]
        qs.append(u)
        ys.append([rev[q] / rev[q - 4] - 1 for q in u])
    return qs, ys


def z(v):
    m = mean(v)
    sd = (sum((x - m) ** 2 for x in v) / len(v)) ** .5
    return [(x - m) / sd for x in v]


def ranks(groups):
    """Pooled ranks after demeaning within company, split back by company."""
    flat = [x - m for g in groups for m in [mean(g)] for x in g]
    r = [0.0] * len(flat)
    for k, i in enumerate(sorted(range(len(flat)), key=flat.__getitem__)):
        r[i] = k - (len(flat) - 1) / 2
    it = iter(r)
    return [[next(it) for _ in g] for g in groups]


def tone(rng, qs, sticky, shared):
    lo, hi = min(map(min, qs)) - 14, max(map(max, qs))
    common = [rng.gauss(0, 1) for _ in range(hi - lo + 1)]
    out = []
    for q in qs:
        lev, x = [], 0.0
        for c in common:
            x = sticky * x + (1 - shared) ** .5 * rng.gauss(0, 1) + shared ** .5 * c
            lev.append(x)
        w = [0.0] + [b - a for a, b in zip(lev, lev[1:])]
        out.append([w[i - lo] - mean(w[i - lo - 4:i - lo]) for i in q])
    return out


def pvalues(rng, x, y):
    rx, ry = ranks(x), ranks(y)
    obs = abs(sum(map(dot, rx, ry)))
    table = [[dot(a[j:] + a[:j], b) for j in range(len(a))] for a, b in zip(rx, ry)]
    shuf = shift = 1
    for _ in range(REPS):
        shift += abs(sum(rng.choice(t) for t in table)) >= obs - 1e-9
        shuf += abs(sum(dot(rng.sample(a, len(a)), b) for a, b in zip(rx, ry))) >= obs - 1e-9
    return shuf / (REPS + 1), shift / (REPS + 1)


def scenario(a):
    name, sticky, shared, r, runs, seed = a
    rng, (qs, ys) = random.Random(seed), load()
    hit = [0, 0]
    for _ in range(runs):
        x = tone(rng, qs, sticky, shared)
        if r:
            x = [[r * a + (1 - r * r) ** .5 * b for a, b in zip(z(y), z(t))] for t, y in zip(x, ys)]
        for i, p in enumerate(pvalues(rng, x, ys)):
            hit[i] += p <= .05
    return name, hit[0] / runs, hit[1] / runs


if __name__ == "__main__":
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 800
    for s, y in zip(PANEL, load()[1]):
        m = mean(y)
        d = [v - m for v in y]
        print("%-20s n=%2d  surprise lag-1 autocorrelation %+.2f" % (s, len(y), dot(d, d[1:]) / dot(d, d)))
    jobs = [("no link, tone unrelated quarter to quarter", 0, 0, 0), ("no link, tone persists", .8, 0, 0),
            ("no link, tone persists and is half shared", .8, .5, 0)] + [
            ("true link r=%.2f" % r, .8, 0, r) for r in (.15, .2, .25, .3)]
    print("\nshare of %d runs called significant at 5%%\n%-46s %8s %8s" % (runs, "", "shuffle", "shift"))
    with Pool(min(len(jobs), max(1, os.cpu_count() - 2))) as p:
        for row in p.imap(scenario, [j + (runs, 11 + i) for i, j in enumerate(jobs)]):
            print("%-46s %8.3f %8.3f" % row, flush=True)
