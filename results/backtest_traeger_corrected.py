#!/usr/bin/env python3
"""Traeger backtest with S1/S2 as the prereg defines them (tone_within, not tone_mean).

Reads the `signal` column aggregate.py already computes. Standard library only.
"""
import csv
import os
import random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REPS = 10000


def load(*p):
    with open(os.path.join(ROOT, *p)) as f:
        return {r["fiscal_quarter"]: r for r in csv.DictReader(f)}


def rho(a, b):
    def rank(v):
        r = [0] * len(v)
        for k, i in enumerate(sorted(range(len(v)), key=lambda i: v[i])):
            r[i] = k
        return r
    a, b, m = rank(a), rank(b), (len(a) - 1) / 2.0
    return sum((x - m) * (y - m) for x, y in zip(a, b)) / sum((x - m) ** 2 for x in a)


def main():
    rev = {q: float(r["revenue"]) for q, r in load(
        "data", "barbecue-grills-2024", "traeger-inc", "fundamentals.csv").items() if r["revenue"]}
    t, w = (load("data", "bbq-backtest", c, "quarters.csv") for c in ("traeger-inc", "weber-inc"))
    sig = lambda d, q: float(d[q]["signal"]) if q in d and d[q]["signal"] else None
    rows = []
    for q in sorted(rev):
        p = "FY%d%s" % (int(q[2:6]) - 1, q[6:])
        # FY2026Q3 onward belongs to the frozen prereg, not to this backtest
        if p in rev and q < "FY2026Q3" and sig(t, q) is not None:
            rows.append((sig(t, q), sig(w, q), rev[q] - rev[p]))
    for name, pts in (("S1", [(a, s) for a, _, s in rows]),
                      ("S2", [(a - b, s) for a, b, s in rows if b is not None])):
        x, y = [i[0] for i in pts], [i[1] for i in pts]
        hits = lambda v: sum((i > 0) == (j > 0) for i, j in zip(v, y))
        rng, ge, ext, r = random.Random(1), 0, 0, rho(x, y)
        for _ in range(REPS):
            v = x[:]
            rng.shuffle(v)
            ge += hits(v) >= hits(x)
            ext += abs(rho(v, y)) >= abs(r) - 1e-12
        print("%s  hits %d/%d  always-negative %d/%d  P(null>=obs) %.2f  rho %+.2f  p %.2f" % (
            name, hits(x), len(y), sum(j < 0 for j in y), len(y), ge / REPS, r, ext / REPS))


if __name__ == "__main__":
    main()
