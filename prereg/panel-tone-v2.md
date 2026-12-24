# Prereg v2 — does review tone carry information about revenue surprise? A panel test

**Status: DRAFT. Not frozen. Not in force.** It becomes a prereg only when §7 is
satisfied and its hash is recorded in `CHANGELOG.md`. Until then no result may cite it.

Supersedes nothing. `prereg/traeger-tone-v1.md` stays frozen over FY2026Q3+ and is a
separate, already-weakened document.

## 0. What the author has seen, stated first

The v1 hypothesis was backtested on Traeger over 15 quarters whose revenue the author had
already seen (`results/backtest-traeger-tone-v1.md`). On the signal v1 specifies, S1 hit
8/15 and S2 7/15 against 10/15 for always guessing negative, with Spearman +0.21
(p = 0.46) and +0.06 (p = 0.83). That is no evidence of a signal, and too few quarters to
rule one out.

An earlier version of that backtest used the wrong column, `tone_mean`, and showed a
negative association (−0.51 and −0.54). The author saw those figures too. They are not a
result for v1's signal and nothing in this document rests on them.

**Therefore Traeger and Weber are excluded from the test set.** Their quarters cannot
appear in any confirmatory analysis here, under any specification. They may appear only
in §3's lag estimation, which touches no revenue figure.

**Seen for the seven companies in §2:** their review volumes by quarter, their most-reviewed
product names, their reported revenue histories, and the public fact of BowFlex's Chapter 11.
**Not seen:** any review scored for tone. No tone figure exists for any of the seven as of
2026-12-25. Membership was decided on review depth and revenue concentration only.

## 1. Hypothesis

> Within a company, the quarter-over-quarter move in its customer-review tone is
> rank-associated with that quarter's reported revenue surprise against a seasonal
> naive expectation, and the association has a consistent sign across companies.

**The direction is not asserted.** The primary test is **two-sided** and no one-sided test
is declared in either direction. The corrected v1 backtest gives no reason to expect one.

Falsified if the pooled association does not separate from the within-company shift null
in §4.

## 2. The test set, frozen before collection

| company | usable quarters, L=0 | L=1 | share of revenue the measured line covers |
|---|---|---|---|
| BowFlex (formerly Nautilus) | 46 | 47 | 1.00 |
| e.l.f. Beauty | 37 | 38 | 1.00 |
| The Simply Good Foods Company (Quest and Atkins pooled) | 28 | 28 | 0.885 |
| Purple Innovation | 26 | 26 | 1.00 |
| Garmin (Fitness and Outdoor) | 22 | 23 | 0.609 |
| Olaplex | 15 | 16 | 1.00 |
| Hamilton Beach Brands | 12 | 13 | 1.00 |
| **total** | **186** | **191** | |

Quarters are from `data/_route-tests/usable-quarters/`, shares from
`data/_route-tests/concentration-gate-2026-10-26.json`.

| excluded | why |
|---|---|
| Traeger, Weber | spent (§0) |
| YETI | 0.581, under the 0.60 concentration floor; its reviews were also already scored |
| Toro, Peloton, Spectrum Brands, Cricut | under the concentration floor |
| GoPro, Honest Company | their filings' notes do not show the share |
| WD-40 | 2 usable quarters, too few to show a pattern within a company |
| SharkNinja, Solo Brands | too few usable quarters |
| BellRing Brands, Turtle Beach | never put through the depth recount or the concentration check |

Membership is fixed by this document. A company is **not** added after collection
begins, and a company whose collection disappoints is **not** dropped — it is reported
with whatever quarters it yields, or reported as yielding none. Both failure modes are
how a seven-company panel becomes a one-company panel by accident.

Each company's reviews come from its brand-hosted Bazaarvoice display API, using the
deployments named in `data/_route-tests/usable_quarters.py`. Product families are selected
by the §1 rule in `CONTRACTS.md` — catalogue breadth, before any review is scored —
and the selection is written into `groups/` and hashed before scoring runs.

**Expected size: up to 186 company-quarters at L=0 and 191 at L=1.** The count read up to
40 catalogue entries per brand, and the declared product families may hold fewer reviews,
so it is re-run on the declared families before freezing. If the scored panel lands below
40, the test is reported as underpowered and no verdict is spoken.

## 3. Quarter alignment, settled before the outcome is touched

v1 aligned reviews in quarter Q to revenue in quarter Q without checking whether that
is even the right pairing. A review is written after a purchase, so review-quarter and
purchase-quarter differ by an unknown lag, and a signal aligned to the wrong quarter
cannot work however good it is.

The lag is estimated **from review data only**, using no revenue figure, so it spends no
outcome:

1. On Traeger's and Weber's already-collected reviews — permitted here precisely because
   revenue is not involved — measure the distribution of (review date − purchase or
   ship date) wherever the platform exposes both fields.
2. Where it does not, measure the lag between a product's first-available date and its
   first review, as an upper bound on how late reviews arrive.
3. Take the **median** lag, rounded to whole quarters, as **L**.

**L is written into this file before §7 freezes it, and is then fixed.** The signal for
revenue quarter Q is built from reviews in quarter **Q + L**. One alignment is tested,
not several. If the estimate is ambiguous between two values, both are declared now and
counted as two specifications in §4.

### The measurement, run 2026-10-22

No route exposes a purchase or ship date, so method 1 was unavailable. Lag was estimated
from **stated ownership duration in review text** — a review-only field, touching no
revenue figure.

| | Traeger | Weber |
|---|---|---|
| reviews stating a duration | 614 / 3,840 (16.0%) | 3,621 / 41,775 (8.7%) |
| bought within ~1 month | 38.9% | 53.1% |
| ~1 quarter earlier | 12.7% | 24.0% |
| ~2 quarters earlier | 6.7% | 1.9% |
| **7.5+ months earlier** | **41.7%** | **21.1%** |
| median months owned | 4.0 | 1.0 |
| implied L | **1** | **0** |

> **`L ∈ {0, 1}`.** The estimate is ambiguous between two values and §3 requires both to
> be declared and counted. L=0 and L=1 are each run as full specifications; neither is
> promoted to primary after the fact.

**The estimator's own bias, stated:** fewer than one review in six states a duration, and
a reviewer who has owned the product for years is more likely to mention it than one who
bought it last week. The long tail is therefore overstated. The measurement establishes
that a wide spread exists; it does not pin its shape.

## 4. Signal, endpoint and analysis

```
tone_move(Q)   = signal(Q+L)                        # quarters.csv column `signal`
expected_rev(Q)= revenue(Q−4)                       # seasonal random walk, unchanged
surprise(Q)    = reported_revenue(Q) − expected_rev(Q)
surprise_pct(Q)= surprise(Q) / |expected_rev(Q)|    # scale-free, required for pooling
```

**The tone input is the `signal` column of `quarters.csv`, read as written by
`aggregate.py`.** It is `tone_within(Q) − baseline_prior4(Q)`, where `baseline_prior4` is
the mean of `tone_within` over the four quarters before. It is never recomputed in the
analysis script, and `tone_mean` is never substituted for it, including where `signal` is
blank. This is the construction v1 fixed, and CORE-PROMPT §7 allows only the within
component to feed the signal; it was not chosen by comparing results.

A blank `signal` means the quarter is not testable. Because `tone_within` is itself a
change between two adjacent quarters, a non-blank `signal` needs **six consecutive
quarters** at or above the review floor: Q and the five before it.

Tone comes from rubric **v1** scored by **`claude-haiku-4-5-20251001`** at temperature
0 — the pairing calibrated at quadratic-weighted kappa **0.811**, adjacent agreement
0.900. A change to rubric or model voids this document. Sampling is **50 reviews per
company-quarter**, seeded, drawn before any score is seen, with the drawn ids recorded.
Quarters under **30 text-bearing reviews** are excluded, as in v1.

**Primary test.** Rank-correlate `tone_move` with `surprise_pct` across all
company-quarters, after demeaning both within company so that cross-company level
differences cannot create the association. Two-sided. Significance from a
**within-company circular shift**: in each of 10,000 replicates, every company's tone
series is rotated by its own random number of positions along its usable quarters, wrapping
at the end, while its revenue series stays put. The p-value is
(1 + replicates at least as extreme) / (1 + 10,000).

An earlier draft shuffled quarters freely within a company and claimed that preserved
autocorrelation. It does not. Checked on random tone against the panel's real surprise
series (`data/_route-tests/null_method_check.py`, 800 runs per row, nominal 5%):

| | free shuffle | circular shift |
|---|---|---|
| no link, tone unrelated quarter to quarter | 0.000 | 0.039 |
| no link, tone persists | 0.009 | 0.039 |
| no link, tone persists and is half shared across companies | 0.011 | 0.051 |
| true link, r = 0.15 | 0.403 | 0.564 |
| true link, r = 0.20 | 0.716 | 0.839 |
| true link, r = 0.25 | 0.904 | 0.946 |

The free shuffle is far too strict here and misses real links; the shift stays close to
5%. The method was chosen on synthetic tone, before any tone existed for these companies.

**Declared tests, counted.** `specifications_tested = 6`: the primary test and secondaries
1 and 2 below, each at L=0 and L=1. Secondary 3 is a robustness check on the primary, not
a further specification.

1. the peer-relative construction (S2 in v1), where a group has a second reachable member.
   No peer is declared for any of the seven yet. If none is by the freeze, this test is
   removed and `specifications_tested` becomes 4;
2. the sign-agreement test v1 used, reported **beside its base rate**, retained only so
   the two documents are comparable;
3. leave-one-company-out: the primary statistic recomputed seven times, each omitting one
   company. **An association that survives only with one particular company present is
   reported as a single-company finding, not a panel result.**

All are reported whichever way they fall. Multiplicity is acknowledged rather than
corrected away: with six specifications, a single p near 0.05 is not evidence, and the report
says so in those words.

## 5. What would count, decided now

| outcome | how it is reported |
|---|---|
| no separation from the null | **the hypothesis is dead.** Not re-specified, not re-run, not threshold-tuned. |
| separation, but fails leave-one-company-out | a single-company observation, needing a new panel |
| separation, surviving leave-one-out, sign consistent | **the strongest thing this project can produce from history**, and still not a verdict — it licenses an out-of-sample test, nothing more |
| fewer than 40 company-quarters | underpowered; measurements published, no verdict |

**Power, stated honestly.** In the synthetic check in §4 a true within-company link of
r = 0.20 is found about 84% of the time and r = 0.15 about 56%. Those are best cases: they
assume tone lines up with the right quarter and use every counted quarter, and confound 6
says real purchase dates are smeared. A null result therefore means "no moderate link
found here", never "no effect".

## 6. Confounds, declared now

1. **Seven companies is n=7, and unevenly so.** BowFlex, e.l.f. and Simply Good Foods supply
   111 of the 186 quarters (60%), and BowFlex's revenue ends in 2023Q4. The leave-one-out
   test exists because of it.
2. **Brand-moderated reviews.** Every route is a platform the company itself administers,
   with most reason to remove negative reviews when tone would otherwise fall. The
   Traeger deletion test found 0% absent across four sources; that is one company.
3. **Coverage is known for the product line, not for the products.** §2's shares describe
   the line the reviews belong to. How much of it the declared families represent has not
   been measured. Garmin clears the floor by under one point, and its share spans two of
   five segments.
4. **Shared shocks.** The panel spans 2020–2022, when several of these companies' sales and
   buyers moved together. The shift treats companies as independent. The half-shared row in
   §4 shows no inflation when tone is shared, but only for that synthetic case.
5. **Discounting as a non-predictive mechanism.** A promotional quarter can raise review
   tone (buyers got a bargain) while revenue falls — producing a negative
   association with no forecasting content. This design **cannot** distinguish that from
   a real leading indicator. Doing so needs price or promotion data the project does not
   have, and that limitation is reported with any positive result.
6. **Purchase dates are smeared, not lagged** — the §3 measurement's real finding, and
   the most likely reason v1 failed. A quarter's reviews mix purchases spanning years
   (41.7% of Traeger's duration-stating reviewers bought 7.5+ months earlier), so no
   choice of L maps a review quarter cleanly onto a revenue quarter. This attenuates any
   true association toward zero by an unmeasured factor, which means **a null result here
   is even weaker evidence of absence than §5's power note already says.** Fixing it
   needs a purchase-dated review source, which no reachable route provides.
7. **The within/mix decomposition remains provisional**, traceable to a second-hand
   reconstruction rather than the source paper.

## 7. Freezing

This document is frozen only when all of the following are true, in this order:

1. §3's lag measurement has run and **L is written in above**;
2. the product families for all seven companies are declared and hashed in `groups/`, and
   the usable-quarter count is re-run on them and written into §2;
3. **no review from any of the seven has been scored**;
4. the file's sha256 is recorded in `CHANGELOG.md`.

Then collection runs, then scoring, then the analysis **once**.

## 8. What this never produces

No buy, sell, hold, target, position size or allocation, under any result.
`CORE-PROMPT.md` §1.1 is not relaxed by a passing test. The outputs are the effect, its
interval, the null, the base rate, the leave-one-out table and the declared confounds.
