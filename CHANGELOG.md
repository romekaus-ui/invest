# Changelog

## 2026-10-20 — scoring costs ~20x less, and caching is not why

Scoring measured **$0.0040/review**: $5 of credit bought 1,241 reviews and ran out
mid-run on Weber, leaving 5,794 unscored at **$23**. Three changes to
`score_reviews.py` take that to **$1.14** on the briefed burn rate. Two of the three
work. The third does not, and the interesting part of this entry is the third.

### Prompt caching does not engage on this model, and was measured rather than assumed

The rubric is the whole of the cacheable prefix, byte-identical on every call, and was
being re-sent 5,794 times. Putting `cache_control` on the system block is the obvious
90% saving on input tokens — except that **the minimum cacheable prefix is
model-dependent, between 512 and 4,096 tokens, and a prefix below it is accepted and
caches nothing with no error at all.**

Measured 2026-10-20 on `claude-haiku-4-5-20251001`: the rubric prompt counts **644
input tokens** against that model's **4,096-token minimum**, and
`cache_read_input_tokens` stayed at **0 across 48 live calls**.
`cache_creation_input_tokens` was 0 too, so nothing is written and there is no 1.25x
write premium being paid for a cache nothing reads — which is why the marker is kept
rather than removed. It becomes live, unchanged, on a model with a lower minimum.

**The caching contribution to every cost figure below is $0.00.** A run that had
inferred the discount from the request being accepted would have reported a saving it
never received, and the bill would have been the only thing to say otherwise. Every run
now carries a `cache.engaged` verdict read from `usage`, and `--require-cache` turns a
non-engaging cache into a refusal about the cost *claim* — not about the scores, which
are unaffected either way.

### Sampling, and why it is a methodology change

The per-quarter floor is 30 reviews. Weber averages 509, so scoring all of them pays
17x for precision the method never asks for. `--sample-per-quarter N` scores at most N
per quarter — measured on Weber: **6,106 reviews to 600 at N=50, 10.18x fewer calls,
and not one of the 12 quarters falls below the floor.**

Built as a method rather than a cheaper loop:

- the seed comes from `env_stamp.stage_seed("scoring_sample")` (a new stage offset, 4),
  so two sessions cannot each invent one;
- the draw is a function of **(review ids, quarter, seed)** and nothing else. It is
  taken over the full quarter population and only then intersected with what is already
  scored, so resuming an interrupted run cannot move it — if it had drawn from "not yet
  scored" it would depend on how far the previous run got;
- a partial Fisher-Yates prefix over the **sorted** ids, using only `randrange()` as
  `numeric-stack.md` §3 requires. Sorting makes it independent of row order in
  `reviews.csv`; the prefix makes it **nested in N**, so raising N deepens a quarter
  instead of redrawing it;
- quarters come from `aggregate.period_label`, imported rather than reimplemented: a
  sampler drawing on a different boundary from the one the aggregator buckets on would
  record a sample against periods that do not exist downstream;
- the manifest records N, the seed, the drawn ids per quarter, **the population each was
  drawn from, and that population's id-set sha256** — so a quarter sampled to 150 cannot
  be read as a quarter that genuinely held 150, nor as one whose population has since
  changed underneath it;
- a quarter shorter than N is taken whole; one under 30 is insufficient exactly as it
  always was, and is recorded rather than quietly producing a thin number later.

**Flagged, not worked around:** `aggregate.py` refuses a `reviews.csv` row with no score
row, which is right for a full run and exactly wrong for a sampled one. A sampled
company therefore **scores but does not aggregate** until that stage reads the new
manifest block and carries an `n_population` column beside `n_reviews`. The scorer does
not edit `aggregate.py`; `SAMPLING_DOWNSTREAM` states what is needed and every sampled
run prints it.

### Batch, and the constraint over all three

`--batch` routes the same one-review requests through the Batches API at 50% off,
keyed on `custom_id` throughout — results arrive in any order, and nothing is read by
position. `errored`/`canceled`/`expired` are counted as **transport** failures, not
malformed responses: the model never answered, and reading an outage as a scorer problem
is the confusion that split exists to prevent. `output_config`'s JSON schema is accepted
in batches (0 malformed in 40). The synchronous path is untouched, and `--batch` is
refused with `--calibrate`.

The constraint outranking all three is that the scorer must keep giving the same answer
to the same input — the gate passed for `(v1, claude-haiku-4-5-20251001)` at temperature
0, kappa 0.811 against 100 human labels, and covers that scorer and no other. So the
request body is built in **one** place for both paths, and `validate_request_params`
refuses six ways it could stop being that scorer.

**Verified, not assumed:** 40 already-scored Traeger reviews, stratified across the full
tone range, re-scored through the new batch+cache path — **40/40 exact on tone, 40/40 on
all three tags, no disagreement anywhere.** `count_tokens` separately confirms the bare
string, the single text block, and the block carrying `cache_control` all count 644
input tokens, so moving the rubric into a block to hang the marker on it did not change
the prompt.

### Measured cost

| | Weber's remaining 5,794 |
|---|---|
| as briefed, all of them, synchronous | **$23.18** |
| \+ sampling only (N=50) | $2.28 |
| \+ sampling + batch (caching contributing $0.00) | **$1.14** |

Per review, measured from `usage` on 40 real reviews: **$0.001250** synchronous,
**$0.000625** on the batch tier, at 1,035 input and 43 output tokens per review.

**Unsettled:** that measured per-review cost is ~3.2x *lower* than the $0.0040 the $5
credit implied, so the same 5,794 reviews unsampled would be $7.24 rather than $23 on
token cost alone. The $5 evidently also funded other work that day — the 2026-10-14
`output_config` experiment, calibration draws, aborted runs — and it cannot be
attributed from here. The projections above are given on **both** bases; the measured
figure is the one to project from, since `usage` is what billing is computed on.

### §5

The refusal audit now covers `score_reviews.py` as well as the collector, and earned
its place on the first run: the "per-review text in the system block" guard **could not
fire**, because a system block with the review appended also fails the byte-equality
check that ran first. Reordered so both are reachable. The audit also found **18
refusals that were already in the file and had never fired** — the same finding it made
on the peer-group component, where it was 24 of 70 — and those are covered too,
including the benign near-miss twin of the id-collision guard: an *exact* duplicate row
must be dropped and counted, not refused, or the guard gets switched off and then guards
nothing.

**73 of 73 refusal sites across both components now fire.**

## 2026-10-17 — the peer-group component learns the `route` field

`CONTRACTS.md` §1 was amended on 2026-10-15 to add **`route`** per product, because
Amazon is no longer the only sensor: a brand's own review platform serves its reviews
through a display API whose key the platform's CDN publishes, in the clear, to every
visitor's browser. `declare_group.py` only understood Amazon, so the `barbecue-grills`
revision that needed the new route produced six refusals per product — an empty ASIN, an
unknown marketplace, a missing parent, no verification, no brand, no continuity reason.

### An absent route is `amazon`, and `SCHEMA_VERSION` deliberately did not move

The default is what keeps the six declarations frozen before the field existed valid
without touching them, and §1.5 forbids touching them. The schema version was **not**
bumped for the same reason: `verify` only contract-revalidates files at the current
schema, so bumping would have marked all twelve frozen versions STALE and stopped
revalidating them — trading a real, continuing check for a nominal one. The extension is
additive and every frozen file still satisfies the current validator, which was checked
rather than assumed. The accepted cost: an older copy of the script would read a
brand-route product as a malformed Amazon one. There is one copy and it is this one.

### The brand route gets equivalents, not exemptions

- **`review_family` is this route's `parent_asin` and is just as required.** The platform
  pools across a product *family* exactly as Amazon pools across variants. `TFB57GLE`
  (Pro 575) and `TFB78GLE` (Pro 780) are different grills at different prices and return
  **identical 1,215-review id sets**; `TFB89BLF`/`TFB65BLF` likewise. `check-products`
  establishes the family by **comparing the returned review-id sets pairwise** across the
  whole draft, and two products in one family are refused — inside one member, where they
  would be counted twice, and across two, where the members would be scored on the same
  reviews. Confirmed live: a first-page id-set fingerprint is identical for each pooled
  pair and disjoint between families, so the cheap check detects the real defect.
- **`verification` records what the API can establish**, including whether dates sort
  descending **verified against the dates**. A record claiming verified order while also
  recording inversions is refused as a contradiction: that is what a parameter-trusting
  check looks like from outside, and §3 records the same claim being false on Amazon.
- **Liveness is its own check.** The newest review's age is recorded, and a deployment a
  year without a review must carry a written finding. Not a refusal — Owala serves 14,029
  reviews flawlessly with a newest of 2022-07-28, and is still usable inside a window
  ending mid-2022; refusing would push the product out of the file and hide what was found.
- **The brand-in-the-served-name check is relaxed on this route and nowhere else**, on
  measurement rather than convenience: four of the five Weber grills are served as e.g.
  "Spirit II E-210 Gas Grill (Liquid Propane)", with no "Weber" in them. A rule that
  refuses four correct products teaches people to write around it. The name *comparison*
  still applies on every route, and caught six of seven on the first brand-route draft.

### Three defects the first live run found, which reading had not

1. `brand_passkey` was called with three arguments and takes four. The route had never
   been run end to end and raised on the first product.
2. The served name was read off the reviews query's `Includes.Products`, which carries the
   whole pooled family — so its first entry is *a* product of the family, not the one
   asked for. `TFB57GLE` came back "Pro 780" and `TFB88PZB` "Pro Series 22", against "Pro
   575" and "Pro Series 34" from a direct `Id:eq:` lookup. **A name check reading the
   wrong name is worse than none**, because it fails in the direction of agreeing with
   whatever was declared.
3. `oldest` was the oldest row of the *sample* and read like the family's reach. Reach is
   two numbers; the sample answers only the forward one. Renamed `oldest_in_sample`, with
   `first_review` asked for directly in one request and `reach_years` beside it.

### The defect that would have broken the cadence in a week

The family fingerprint was first taken over the **newest** page of review ids. That is
wrong in a way nothing in the test suite or the first live run could show, because it only
appears on the *second* measurement: one arriving review changes the newest page, so the
next cadenced `reresolve` would have reported **every live product as `reparented`** and
stage G would have refused a perfectly healthy group within seven days.

Found by asking what the next sweep would see rather than what this one saw, and fixed to
the **oldest** page, which is stable against arrivals and costs nothing in discrimination.
Measured 2026-10-17: Traeger's Pro 575 oldest page spans 2019-03-20..2019-06-30 while its
newest spans 2024-06-13..2026-10-11 and the two are **disjoint**; the pooled pair
`TFB57GLE`/`TFB78GLE` still shares 100 of 100 oldest ids and fingerprints identically, and
a distinct family shares zero. A family is identified by its history, not its last page.
What still moves the fingerprint is an old review being **deleted** — a finding worth
having on a route where the company being measured runs the moderation queue.

This is a tightening rather than an addition, so it **did** bump `SCHEMA_VERSION`, to 2,
and `barbecue-grills` v3 was superseded by v4 within the hour, before any collection. v3
is kept, not rewritten.

But the blunt staleness test — `schema_version == SCHEMA_VERSION` — would then have
stopped contract-revalidating the six amazon declarations, twelve frozen versions, over a
change that cannot touch them. **That is the §5 failure wearing a version number**: a
check that quietly stops checking. So `revalidatable()` says what actually changed: a file
at the current schema is revalidated, and so is an older file carrying no brand-route
product. Only `barbecue-grills` v3 is reported STALE, and `verify` has no breaks.

### Aligning to §2b, which was settled while this was being built

§2b landed on `main` during this work ("Settle the brand route in the contracts, before
anything builds on it") and keys **every** route on one column called **`family`** — the
parent ASIN on an Amazon route, a declared family label on a brand route. The collector
reads `family` off the group file, so a declaration carrying only a fingerprint under a
different name would have validated perfectly here and been **uncollectable**. That is
precisely the failure this file opens with: components built in parallel against a
loosely-described interface, none of which could be invoked.

So `family` and `family_product_ids` are now required per brand product, and the §1 view
emits exactly the keys `groups/pellet-grills.json` carries, `site` spelled out included.
The id-set fingerprint stays where it belongs, in the verification record, as the
**evidence** that two labels are not secretly one family. Both directions are refused: two
products with the same fingerprint, and — the direction nothing else catches — two
products with *different* fingerprints sharing one label, which every fingerprint check
passes before the collector fuses two unrelated families into one series.

**Membership is a separate claim from identity, and is not established.** Comparing the
twelve declared products against each other proves they are twelve *different* families;
it does not prove what else is in any one of them. So `family_product_ids` holds only the
compared ids and `family_verified` is **false** for all twelve, which is what §2b demands
of a family with no compared sibling. Establishing membership needs a catalogue sweep this
component does not do.

### The cost: three freezes in an hour, and the ordering lesson

`barbecue-grills` went v3 → v4 → v5 in an hour, v3 and v4 superseded for defects found
immediately after freezing: newest-end fingerprints, then the missing §2b join key.
Nothing was collected against any of them, so nothing downstream is wrong — but the
versions are churn, and **the lesson is the ordering, not the schema**. The integration
check against the settled contract belonged *before* the first freeze. The superseded
versions are kept rather than tidied away, because that is what the chain is for.

`revalidatable()` was also sharpened in passing. Using the schema *number* as the test
called v5 stale although its content satisfies the current validator exactly; it now tests
the **shape** — are the fields the bumps added present — which is the question it always
meant. v3 and v4 are STALE, v5 and all twelve Amazon versions are fully revalidated, and
`verify` reports no breaks.

### §5: 96 refusal sites, all tripped

26 new sites arrived with the route field; 26 cases that demonstrably trip them arrived
with them, and the suite went from 187 to 290 checks. The must-pass half is pinned as
hard as the refusals, because a verifier that fires on a legitimate declaration gets
switched off within a week and then guards nothing. A new validator helper has to be
added to the audit's `GUARD_FUNCS` or its refusals are silently excluded — the same
invisible failure the audit exists to catch.

### `barbecue-grills` v5, the revision this unblocked

Both members moved from the Amazon route to their own Bazaarvoice deployments: Traeger 7
families, Weber 5, measured 2026-10-17 as **12 distinct families with zero review-id
overlap between any pair**. Declared with `readings_at_declare: 0` — no review text has
been collected for this group, so it is still declared before collection. (v3 and v4
were the same declaration before the two fixes above.)

Why: Amazon caps a pass at ~100 reviews per filter combination, which on these grills
buys weeks; Traeger's own deployment serves 7.6 years at 97–100% text with no cap and a
newest review 5 days old. Nothing about either company changed, and no member, brand,
concentration figure or substitutability reason moved.

**Two findings the declaration carries.** Two of the seven Traeger families are served
"In Store Only" and are declared for the history they hold rather than for new sales — if
withdrawn, that family's series ends and is recorded as ended, never swapped. And Weber's
text fraction has fallen from 100% in 2019 to 29–37% now, so its scored population is a
shrinking minority of its rated one and must be reported with every Weber reading.

## 2026-10-17 — the collector learns a third route, and depth stops being the wall

`collect_reviews.py` knew only Amazon: `SessionRoute`, `ApifyRoute`, `OxylabsRoute`,
`RainforestRoute`. A group declaring a brand-platform product could not be collected at
all, so stage C was unreachable for every company whose review depth lives on its own
site rather than on Amazon's.

### `BazaarvoiceRoute` — Route C

A brand pays Bazaarvoice to host and **render** its reviews, and the renderer is
JavaScript in every visitor's browser. That JavaScript needs a display key, so the
brand's own CDN publishes one in the clear to everybody. The route reads the same key
from the same public file and calls the same documented endpoint the widget calls. No
account, no key of ours, no credential, no cookie, nothing logged into, no bot challenge
to evade — and no cap: `Limit` tops out at 100 but **`Offset` paginates to exhaustion**.

Measured on Traeger (NYSE:COOK), `traegerservice` / `TFB57GLE`, 2026-10-17:

| | Route A | Route B (best) | **Route C** |
|---|---|---|---|
| returned | 8 | 100 | **1,183** |
| span | — | 20 days | **7.6 years** |
| coverage | 0.09% | 1.0% | **97.4%** |
| newest review | 47 days | 2 days | **6 days** |
| cost | — | $0.63 | **$0.00** |

**This is the first route on the project that reaches the requested window.** Everything
in `references/live-collection.md` establishes that Amazon caps pagination per filter
combination, so ~100 is the ceiling per pass however much is spent, and that reaching
2024 needs a product too slow to fill its own quarters. That conflict is Amazon's. It
does not exist here.

### `family` is now the join key, for every route

Bazaarvoice pools across a product **family** exactly as Amazon pools across variants.
`TFB57GLE` (Pro 575) and `TFB78GLE` (Pro 780) are different grills at different prices
and return **identical 1,215-review id sets**; nine products resolved to seven families.
So a row keyed on the declared `product_id` claims a narrower population than it holds,
and **dedup by review id does not catch it** — the same failure as `parent_asin`, one
vocabulary along.

`family` holds the parent ASIN on an Amazon route and the verified family label on a
brand route, so downstream has one column to pool on and neither route is special. It is
established by **comparing returned id sets** — never inferred from the product ids
differing, and never summed off `TotalReviewCount`, which double-counts a pooled family
and overstated Traeger's uniques by 30%. A singleton family reads **unverified**, never
verified.

The first row of the committed Traeger file reads *"I was able to purchase the 780 pro"*
and is filed under the declared 575. The pooling is visible in the data itself.

### What the live run caught that fixtures could not

**`verified_purchase` was going to read 0% for a 61%-verified pool.** Traeger carries no
`IsVerifiedPurchaser` on any of its 1,215 rows; the information is in
`Badges.verifiedPurchaser`, present on 744 with a badge *object* as its value. This is
the Apify `Verified`/`VerifiedPurchase` trap one platform along and it is the dangerous
shape — **0% verified is entirely believable**, and it would have reached the
verified-share check as evidence about Traeger's customers rather than about the parser.
Caught by diffing the parsed CSV against the cached raw responses, which is the second
time caching has paid for itself on this project and the first on this route.

The same badges turned up **`incentivizedReview` on 14.7% of the pool** — now a recorded
column, because tone is exactly what an incentive moves.

### Also

- **gzip accepted on key discovery.** Five brands were written off as running no
  deployment in the survey because a gzip body decoded as text is a blob in which every
  regex silently finds nothing — and one of them, Red Bull, was among the best samples
  available. A regex finding nothing is evidence only once the body is known to be text.
- **`newest_review_age_days` per batch.** Depth and liveness are separate questions and
  nothing else in the record answered the second. Owala serves 14,029 reviews flawlessly
  with a newest review of 2022-07-28 — 1,540 days stale, and every other field on such a
  batch reads healthy.
- **`apps.bazaarvoice.com/bfd/v1/...` returns 401 and is left alone.** It would answer a
  forged `Referer` or `Origin`; forging one is what §5 forbids. A self-test asserts
  neither string appears anywhere in the collector.
- **`sort_verified` stays derived from the collected dates**, never from
  `Sort=SubmissionTime:desc`. On Traeger the parameter happened to be honest — 0
  inversions over 1,183 reviews — which is a finding, not an assumption.
- **`provider_cost: 0.0`**, because a zero is a measurement and is the whole reason to
  prefer this route for depth.
- `route` replaces `collection_route` in `reviews.csv`, with the old spelling read back
  so the nine files on disk are not blanked by the rename — `reviews.csv` is derived and
  rewritten, and `DictWriter(extrasaction="ignore")` drops an unknown key without a word.

### §5

Nine new refusal sites, all with a case that trips them; 36 of 36 covered, `MIN_SITES`
raised 20 → 30, self-test 105 → 163 checks. Two were the §5 shape — the FAMILY MISMATCH
refusal, which no real family can reach because every real family *does* share a pool,
and `--require-recency` on the brand route, which needs an ascending brand batch the
descending fixture cannot produce. Verified by deleting the FAMILY MISMATCH test with its
guard left in place: the audit drops to 35 of 36 and names the site.

### Left unsettled

- `aggregate.py` keys its within/mix decomposition on `parent_asin`, which is
  deliberately empty on brand rows, so they would pool into one `""` bucket. The one-line
  fix reads `row.get("family") or row.get("parent_asin", "")` and is correct for both
  routes. It belongs to stage A and is **not** made here.
- The raw cache is 4.6× `reviews.csv`. Committed on the reasoning `.gitignore` already
  gives for reviews, but a weekly cadence across a real group needs a retention policy
  and there is none.

## 2026-10-13 — every guard now has a test that trips it

`CONTRACTS.md` §5 gained the rule *a check that always passes is indistinguishable from
a check that passes*, generalised from three instances on this project: a calibration
gate that read a file the scorer never wrote, a window module that restricted nothing
while keeping the interface of one that did, and this component's no-op assertion
(defect 13). The rule is unenforceable by reading, because the failure looks exactly like
success. So it is enforced mechanically.

### `tests/test_guard_coverage.py`

Parses `declare_group.py` for every refusal site in the validators — every
`...append(<message>)` inside `validate`, its helpers and `parent_drift_state` — then
runs the whole declare-group suite with `validate` and `parent_drift_state` spied on,
recording every problem string any test produced, and asserts each site produced at
least one of them.

**It found 24 of 70 refusal sites had never fired in any test.** Guards nobody had seen
work. All 24 now have a case that trips them; the suite went from 163 to 187 checks.

**The two that mattered most were the lexicon ones.** The performance lexicon and the
popularity lexicon were tested thoroughly at the level of `lexicon_hits` — innocent
sentences, guilty sentences, the brand exemption — and **never once through `validate`**.
So the lexicons could have been disconnected from the validator entirely, or the
validator could have been calling them on the wrong field, and every lexicon test would
still have passed. That is the same shape as the calibration gate: a measurement that was
fine and a wire that was not.

Others worth naming: a share of revenue set alongside `no_public_report`,
`revenue_readable` left true under it, a reporting source outside the contract's enum, a
`declared_at` carrying a wall clock, and a verification that cannot say how it was made
(§1.4). Each was a rule written into the component and never observed holding.

### The audit is itself a check, so §5 applies to it

An audit whose matcher silently matched everything would report full coverage for ever
and look exactly like one that passed. So it carries two negative controls, run every
time rather than remembered from the day it was written: a probe that cannot be in the
output must be reported *uncovered* (catching a matcher that always says yes), and a
probe taken from the output must be reported *covered* (catching one that always says
no). It also refuses to pass if it finds fewer than 50 refusal sites, since a parser that
has stopped seeing them would otherwise report full coverage of nothing.

And it was demonstrated to fail: a throwaway guard that no test exercises was added to
`declare_group.py`, the audit reported `sites never tripped: 1` and named it at its line
number, and the source was restored. A coverage tool that has never been seen to fail is
the thing it exists to prevent.

### Note on what this does and does not buy

Every refusal site now has a test that trips it. That is **not** the same as every
refusal being correct, and it is not line coverage — a site can fire for a reason other
than the one intended, and this audit would be satisfied. What it rules out is the
specific failure that has now happened three times on this project: a guard that cannot
fire at all, which no amount of reading reliably catches.

---

## 2026-10-12 (later still) — stage G re-resolves parents, because declaring is not enough

A gap the collector session found, and it was mine. 163 + 27 tests; all six groups swept
and satisfied.

### The gap

The same-parent refusal in `validate` fires **when a group is declared**. Amazon
re-parents variation families afterwards, so two members declared under distinct parents
can converge later with **no identifier changing anywhere** — not the child ASINs, not
the group file, not its hash. The group is then handing two members identical reviews and
comparing them against each other: precisely the condition already refused, arriving by a
route nothing watched. `CONTRACTS.md` §1 now requires every declared parent to be
re-resolved on a cadence.

### Shape chosen: a separate verb, and a gate that reads it

The contract left the shape to this component. Split in two:

| | |
|---|---|
| `declare_group.py reresolve <id>` | network work; appends what it saw to `<id>.parents.jsonl` |
| `declare_group.py --group <id>` | reads that log and refuses; **makes no network call** |

**Why split.** Stage G is a gate the workflow calls on every run, and a gate that makes
fifteen network requests and can be blocked by the marketplace is not a gate — it is a
second point of failure in front of the thing it is guarding. So the slow, blockable,
schedulable half is a verb, and the gate stays offline, cheap and deterministic. The gate
refuses when the sweep is **missing, stale, incomplete, of an older group version, or
found something**, which means "never checked" and "checked and clean" can never look
alike.

Per product a sweep records `unchanged`, `reparented` (the pool is now a different
variation family), `converged` (**fatal**), `ended` (no longer resolves — the series ends
and is recorded as ended, never swapped), `no_parent_on_page` or `blocked`.

`REPARENT_CHECK_DAYS = 7`, and it is a **component constant, not a per-group field**:
this is an operational property of the instrument, like the request rate, not something
each group declares. Seven days is *chosen, not measured* — nobody knows how often Amazon
re-parents. Short enough to catch a convergence inside one collection cycle, long enough
not to be a second scraping load. It should be revisited once there is a record of how
often `reparented` actually appears, and that record is now being kept.

Three properties worth stating because each one is a decision:

- **`reresolve` never rewrites the declaration.** The collector verifies the parent from
  the page and treats the group file as the declaration rather than the authority.
  Editing the file to match what Amazon now serves would paper over the very convergence
  this exists to find. A real change is a new version through `revise`, with its reason.
- **A blocked sweep is "unchecked", not "checked and clean"** (§3). It is recorded, the
  sweep stops, and stage G says the parents are unchecked.
- **A sweep of an older group version does not satisfy the current one.** Otherwise a
  revision would silently inherit the previous version's clean bill.

### First sweep, measured

All six groups, fifteen products, **every parent `unchanged`** — expected over a few
hours, and the point is that the baseline now exists and the next sweep has something to
differ from.

### The chain machinery is now one module

`chain.py` holds `append` / `read` / `walk` / `line_hash`, used by both
`pool_evidence.jsonl` and the per-group `<id>.parents.jsonl`. Extracted when the second
log needed it, so there is one definition of "chained" and the two cannot drift apart.
The refactor is byte-compatible: the existing 35-line evidence log still verifies.

### Checked, and clear

The collector also found that **`/product-reviews/` does not expose `parentAsin`** while
`/dp/<ASIN>` does, so a parent taken from the reviews page would be asserted rather than
confirmed. Audited every URL this component builds: the only marketplace URL is
`https://<host>/dp/<asin>`. Parents here are confirmed, never asserted.

### Defect

14. **A test asserted the old truth and had to be corrected rather than kept.** `check("stage
    G exits 0 for a declared group", ...)` passed before this change and failed after,
    correctly — a declared group is no longer satisfied until its parents have been
    re-resolved. The temptation was to append a sweep before that assertion so it kept
    passing. That would have preserved a test whose *statement* was now false. It was
    rewritten to assert the new truth — a declared but never-re-resolved group is **not**
    satisfied — which is the assertion worth having, because it is the one a future
    change to the cadence logic would break.

---

## 2026-10-12 (later) — schema 2, and the evidence record made tamper-evident

`CONTRACTS.md` §1 was amended the same day (A1–A4 adopted on `main`, `5473f2f`), and a
peer pointed out the one artefact in this component that a silent edit would not have
shown. Both addressed. 147 + 27 tests, 12 versions hash-clean, stage G satisfied for all
six groups.

### Schema 2

§1 now requires `parent_asin` per product, `no_public_report` / `revenue_readable`
explicit on every member, and `fy_end` in `reporting`. `SCHEMA_VERSION` is 2 and the six
groups were **revised to v2 rather than edited** — the contract genuinely changed, the
member diff is empty, and an empty diff is exactly what a schema-only revision should
leave behind.

`fy_end` is required only for a member whose revenue will be read, and must be *empty*
for one with `no_public_report: true`: nothing publishes a year end for a private
company, so inventing one would be the same class of mistake as inventing a revenue
share. `parent_asin` may be absent from a draft when `check-products` recorded it in the
verification block; the freeze lifts it onto the product, so a frozen file always carries
it.

### The evidence record is now append-only and hash-chained

Raised by the peer who settled the contract, and it was right: `pool_evidence.json` feeds
the counts everyone quotes, and it was the one artefact here held to a lower standard
than the declarations — **while being the artefact this component had already edited.**
Two poisoned records were deleted from it under defect 11. Deleting them was correct;
leaving no trace was not, and a reader afterwards could not tell "never fetched" from
"fetched and wrong".

| File | What it is |
|---|---|
| `pool_evidence.jsonl` | append-only, hash-chained. **The record.** |
| `pool_evidence.json` | snapshot derived from the log, regenerated |
| `pool_evidence.hash` | sha256 of the snapshot |

Every line carries `prev`, the sha256 of the line before it. A withdrawal is an appended
record with a reason, never a deletion. `evidence_log.py verify` exits 2 on a broken
chain, a snapshot that disagrees with the log, or a snapshot edited after it was hashed —
each case has a test that performs the tamper and checks it is caught.

The two deleted records are reconstructed in the log and **marked as reconstructions**,
not dressed up as contemporaneous records, and the opening line says plainly that
everything before it is unwitnessed: a backfill cannot prove the file was not edited
before the log existed. When the genesis line turned out to put a stray `__genesis__` key
in the derived snapshot, the fix was a correction appended to the log and a change to
`derive`, **not an edit of the opening line** — editing it would have broken the chain
and defeated the point of having one.

### The check that would have caught defect 11

`screen_pool.py` now compares the entity name SEC returned against the company name
asked for, and **refuses to record evidence on a mismatch** rather than recording it with
a warning. Wrong evidence that looks right is worse than none.

Tested against the real awkward cases rather than only the obvious ones: it rejects
`EssilorLuxottica S.A.` / `ESTEE LAUDER COMPANIES INC` and `Societe BIC` /
`BLACKBERRY Ltd`, while accepting `Helen of Troy Limited (Hydro Flask)` /
`HELEN OF TROY LTD`, `Church & Dwight Co., Inc. (Waterpik)` /
`CHURCH & DWIGHT CO INC /DE/` and `The Simply Good Foods Company` /
`Simply Good Foods Co`. A parenthetical brand name, a `/DE/` suffix and a dropped article
must not read as a different company, or the check gets switched off.

### Defect

13. **A no-op assertion sat in the new test file.** `check("the snapshot matches the log",
    el.derive() == el.read_json_snapshot() if hasattr(el, "read_json_snapshot") else
    True)` — `read_json_snapshot` does not exist, so the ternary always evaluated `True`
    and the check passed without testing anything. Caught on reading the file back, not
    by running it, because a test that always passes looks exactly like a test that
    passes. Replaced with two real assertions: the snapshot on disk equals what the log
    derives, and the hash sidecar matches the snapshot bytes. Worth recording because the
    whole point of this entry is tamper-evidence, and a test that cannot fail is the
    software equivalent of the mutable evidence file.

---

## 2026-10-12 — peer groups: the contract, the concentration filter, and six groups

Adopted `CONTRACTS.md` §1 as the declaration's own shape, added PLAN.md's concentration
filter with evidence fetched from filings, and declared **six groups covering 15
companies**. 134 tests, all six hash-clean, stage G satisfied for each.

### Built to the contract rather than translated into it

`CONTRACTS.md` §1 field names are now the declaration's field names — `venue`,
`products[].name`, `reporting.{calendar,currency,source}`, a string `seed`, a date
`declared_at`. One schema, no translation layer. Two paths:

- `data/peer_groups/<id>.v<N>.json` — the **declaration of record**: append-only,
  hash-chained, never rewritten.
- `groups/<id>.json` — the **§1 view** the workflow reads, generated from the current
  version with its own in-file `hash` (sha256 of the file minus the hash field). A view
  that fails its own hash is rebuilt from the record with `reemit`, never patched.

Stage G is invoked as `declare_group.py --group <group_id>`, exactly as §4 requires, and
reads a group id and nothing else. Exit codes are §4's: `0` satisfied, `2` integrity
violation, `3` not built.

Also added `schema_version`. `verify` hash-checks every frozen version but
contract-validates only those at the current schema, reporting an older one as *not
revalidated* rather than broken — otherwise one schema change makes every past
declaration look like an integrity violation and the real ones are lost in the noise.

### Four proposed amendments to CONTRACTS.md §1 and §2

Raised because the peer who settled the contract asked for them, and because each one
cost something real to work around. The component conforms to §1 as written in every
case; these are additive.

**A1 — a private member cannot satisfy "no evidence, no member".** §1 holds two rules
that collide: every member needs concentration evidence from its own filing, *and*
`venue: "private"` is valid and useful. Bose, Stanley/PMI, Trove, Red Bull and Weber
publish no periodic report, so the first rule deletes the members the second asks for —
and those are five of the best category controls available. Resolved by asking what the
evidence is *for*: concentration exists so a tone series can be joined to a revenue
series, and a private member has no revenue series to join. A private member may set
`no_public_report: true`, which still requires saying what it sells and where that was
established, forces `share_of_revenue: null`, and sets `revenue_readable: false`. A
listed member is never exempt. **Suggested §1 change:** make the evidence requirement
read "every member whose revenue will be read".

**A2 — §2 should carry `parent_asin` beside `asin`, and this is the one most likely to
bite.** Amazon serves reviews at the *parent* ASIN, pooled across every variant. Of the
15 products declared, **14 are variant children**: the Premier Protein chocolate 12-pack
`B07MJL8NXR` resolves to parent `B0BLGMF97X`, which pools every Premier Protein shake
flavour and pack size. So §2's `reviews.csv` keyed on `asin` alone will contain the
parent's reviews under a child's id, and dedup by `review_id` will not notice. Three
consequences worth writing into the contract: product-level tone is really
variation-family-level tone and should be described that way; choosing a product for
continuity does not buy continuity of the review pool, because Amazon re-parents; and two
members tracking children of one parent would be scored on identical reviews. The
declaration records `parent_asin` and refuses a group where two members share a parent.

**A3 — `reporting.source`'s four values cannot express a global group.** §1 allows `SEC |
companies-house | EDINET | none`. Sonova files to SIX, Samsung to the Korean DART system,
Sony to TDnet, Red Bull is an Austrian GmbH. Extended to add `TDnet`, `SIX`, `DART` and
`other-national`, keeping §1's four spelled exactly as §1 spells them.

**A4 — §1's `reporting` has no `fy_end`, and CORE-PROMPT §5 needs one.** Of the members
declared, the fiscal year ends are `1231`, `0102` (YETI), `1003` (Sonos), `0930`
(BellRing), `0826` (Simply Good) and `0331` (Logitech). Five of six are not 31 December,
and two are 52/53-week years that move annually. §5 forbids aligning two companies'
figures as if their calendars matched; without `fy_end` a downstream stage cannot tell
that they do not. Recorded as an additive field.

### The concentration filter

**A company belongs in a group only if one main product line dominates its revenue, and
that line is what sells on Amazon.** Added as required validation: `dominant_line`,
`share_of_revenue` (a fraction in (0, 1] **or null**), `evidence`, `source_url`.

Evidence is fetched, never asserted. `scripts/screen_pool.py` and
`declare_group.py concentration` pull each US registrant's latest annual report and
capture verbatim windows around a fixed probe set — reportable segments, revenue
disaggregation, revenue by product category — lifted from the archived scorecard's c3 and
c6 probes, which were solving this same question and were right about where to look. The
agent reads the share off that text; the URL recorded is the filing the script fetched.

| Judgement rule | Value | Why |
|---|---|---|
| Concentration floor | **0.60** | PLAN.md states the filter with no number, so one is chosen and recorded. Permissive on purpose: admits a clear dominant line plus a real secondary business, excludes the four-segment conglomerate. The most arguable constant in the component, and it is one constant |
| `share_of_revenue` nullable | yes | A single-segment filer discloses that management runs one business, not that one product is 100% of revenue. **7 of 15 members carry null** with real evidence; inventing 1.00 would have been the dishonest alternative |
| Level of `dominant_line` | the level the **tracked products** sit at | YETI's drinkware alone is 58% and fails; its drinkware and coolers together are 98% and pass, and both are what it sells on Amazon. Traeger's grills alone are 53%; grills + pellets + accessories are 100%. Widening is legitimate only if the tracked products span the wider line |
| `evidence` lexicon | full performance lexicon, brands exempt only | A citation never needs the word "margin". One that reaches for one has stopped citing and started arguing |

### The finding that reframes the component

**The concentration filter, not substitutability, decides most memberships — and it rules
out the household names.**

The substitutability test admits Coca-Cola, PepsiCo, Sony, Apple, Samsung and Sonova. The
concentration filter rejects every one except Coca-Cola: PepsiCo is roughly 55% snacks,
headphones are a rounding error in Sony and Apple, JBL is a rounding error in Samsung,
and Sennheiser consumer audio is small inside Sonova's hearing-aid business.

So **the two groups declared on 2026-10-11 as the component's smoke test — carbonated soft
drinks and over-ear headphones — are the wrong shape for this project**, and both were
retired to `data/peer_groups/pre-contract/` rather than rewritten. They are kept because
they are the evidence that the component was tested against live data, and the two
defects that run exposed are below.

What the filter wants instead is focused mid-caps and private companies: Celsius, YETI,
Traeger, Sonos, Turtle Beach, BellRing, Crocs, e.l.f., GoPro, Purple. PLAN.md's own
archetype list was right and the Pepsi/Coca-Cola framing is an illustration of pairing,
not a quality bar.

### Six groups declared

Every ASIN resolved live against amazon.com; every share quoted from the filing linked in
the declaration.

| Group | Members | Concentration |
|---|---|---|
| `energy-drinks` | Celsius `NASDAQ:CELH`, Monster `NASDAQ:MNST`, Red Bull `private` | Monster **0.924** ("our Monster Energy Drinks segment represented 92.4% … of our net sales"); Celsius null (single operating segment) |
| `insulated-drinkware` | YETI `NYSE:YETI`, Stanley/PMI `private`, Trove/Owala `private` | YETI **0.98** (drinkware 58% + coolers 40%) |
| `wireless-speakers` | Sonos `NASDAQ:SONO`, Bose `private` | Sonos **0.777** (speakers $1,121,808k of $1,443,276k) |
| `barbecue-grills` | Traeger `NYSE:COOK`, Weber `private` | Traeger **1.00** (grills $298,026k + consumables $127,474k + accessories $134,020k = all of $559,520k; grills alone 53.3%) |
| `protein-shakes-and-bars` | BellRing `NYSE:BRBR`, Simply Good `NASDAQ:SMPL` | BellRing **0.817** (shakes $1,892.9m of $2,316.6m); Simply Good null (three brands aggregated into one reportable segment) |
| `gaming-headsets` | Turtle Beach `NASDAQ:TBCH`, Corsair `NASDAQ:CRSR`, Logitech `NASDAQ:LOGI` | all null — single or all-gaming segments, no product-line split disclosed |

`protein-shakes-and-bars` and `gaming-headsets` are the only two with **no comparability
warnings at all**: one marketplace, one calendar, one currency, no private member. The
other four each carry a private member and therefore mixed calendars, which is correct
and recorded rather than smoothed over.

### Scale: what 80 companies actually costs, and whether the pool runs out

The target is ≥80 companies in however many groups fall out naturally, subordinate to the
filter. Measured rather than estimated:

**Cost per stage, measured.**

| Stage | Cost | Scales? |
|---|---|---|
| Screen a pool against filings | **0.7s per company** — 31 filings in 24s | Yes. 80 companies is under a minute |
| Resolve CIK + reporting calendar | within the same EDGAR pass | Yes |
| Resolve and verify ASINs | ~3s per product, paced | Yes |
| **Find a good ASIN per member** | **~1 marketplace search per member, and it needs reading** | **No. This is the bottleneck** |
| Read a share off the evidence | ~1 filing window per member, needs reading | No |

So the mechanical half scales to 80 and beyond; the judgement half costs roughly **one
marketplace search and one filing window per company**, and that is what 80 companies
costs. Six groups and 15 companies were declared in this pass. **At this rate 80
companies is about five more passes of the same size** — not a different kind of problem,
just more of the same one.

**Does the method degrade as it goes?** Not observably across six groups, because the
contract is mechanical: the 6th group was refused for the same reasons as the 1st and the
checker does not get tired. What degrades is **category quality, not method quality** —
and it degrades for a reason worth stating. The categories were worked in roughly
descending order of how obviously focused their companies are, so later groups needed more
hunting for a member that passes the filter. The failure mode to watch is not a sloppier
50th group; it is a 50th group padded with a diversified member because nothing focused
was left in that category. The floor is what stops that, and `share_of_revenue: null`
without evidence is what it would look like if it were happening.

**The pool.** `data/peer_groups/candidate_pool.json` holds 25 categories and 74 distinct
companies, screened in `pool_evidence.json`:

| | Count |
|---|---|
| Distinct candidate companies | 74 |
| US registrants SEC knows | 30 |
| …with a disclosed revenue split to read | **25** |
| Listed outside the US (evidence by hand) | 15 |
| Private (category controls, no revenue) | 26 |
| **US tickers SEC no longer lists** | **6** |

**The defining fact, and the user should hear it plainly: the pool of focused,
Amazon-selling, publicly-reporting consumer companies is roughly 40–60, not 80+, and it is
shrinking.** Six of 36 US candidates (17%) have left the public market recently — iRobot
`IRBT`, Sleep Number `SNBR`, Skechers `SKX`, Vista Outdoor `VSTO`, Voxx `VOXX`, Solo
Brands `DTC` all failed to resolve in SEC's ticker index. Focused consumer companies are
exactly the take-private and delisting targets, so the public half of the pool erodes
while the private half does not.

The target is still reachable as **80 companies in total**, because private members count
and there are 26 of them here. It is *not* reachable as 80 companies whose revenue can
eventually be read: this pool's ceiling is **45** (30 US registrants plus 15 listed
elsewhere), and only 25 of those have a disclosed split to read today. Reaching the high
end would need more categories, not more names in these ones. Planning should assume
roughly **40–50 revenue-readable companies** across 20–30 groups, with private peers
making up the rest as category controls. Padding to 80 public names would require
admitting diversified companies, which is the one thing the filter exists to prevent.

### Defects found

1. **The availability check called every in-stock product unavailable.** Found on the
   first live run: five flagship products, all in stock, all classified `unavailable`. An
   Amazon product page embeds a localisation table carrying the literal string
   `"Currently unavailable."` on *every* page, as the caption the variant selector would
   show if a colour were out of stock. A whole-page substring scan matched everywhere.
   Fixed by stripping `<script>` and `<style>` bodies before any marker is looked for, and
   reading availability from the `#availability` buy box. Pinned by a regression test that
   puts the string inside a `<script>` and asserts `resolved`. **The defect to remember:**
   the check passed its own unit tests on synthetic HTML and was only shown to be inverted
   by live data.

2. **The performance lexicon refused a brand name.** `Momentum` is Sennheiser's headphone
   line and `momentum` is a performance word, so a member was refused for naming the
   product it sells. Fixed with a narrow exemption: a phrase that is one of *that
   member's own declared brands* is not a hit. It cannot be used to smuggle a performance
   word past the check, because declared brands are themselves checked against the titles
   the marketplace served.

3. **A group can be admissible and still be a bad instrument.** `energy-drinks-global`
   (retired) passed the contract clean while mixing amazon.co.uk with amazon.com. Amazon's
   reviewer populations are national, so a peer-relative tone gap across those is partly a
   gap between British and American shoppers before any company difference. Added the
   computed `comparability` block, printed at `check` and `declare` and stamped into the
   frozen file. **Warned, not refused** — a global group is what §2 asks for. The
   remaining weakness is that nobody is forced to act on the warning.

4. **Reviews are not served at the ASIN you choose.** See amendment A2. 14 of 15 products
   are variant children. This is the most consequential defect found and it is not fixed,
   because it cannot be: the parent is Amazon's unit, not ours. It is recorded per product
   so a re-parenting is detectable, and groups sharing a parent are refused.

5. **Grocery ASIN continuity is worst exactly for the core SKU.** The flagship Coca-Cola
   12-can pack is re-listed under fresh ASINs repeatedly; the ASINs that survive a decade
   are odd formats and legacy variants. Choosing for continuity in fast-moving grocery
   pulls *away* from the flagship pack. A property of the marketplace, not fixable here.

6. **An electronics ASIN lives about three years.** Handled by preferring the current
   generation early in its life — WH-1000XM6 over XM5, Tour One M3 over M2 — the clearest
   case where continuity and accumulated review volume point in opposite directions.
   Unfixable in general: those series end in roughly three years and are recorded as
   ended, never swapped for a successor.

7. **Accessory listings crowd out the first-party product.** Searching amazon.com for
   `JBL Tour One M3 Black` returned fourteen results, every one a third-party ear pad,
   case or headband; `Traeger Pro 575` and `Weber Spirit E-310` behaved the same way. The
   brand check does not catch it, because the accessory's title carries the brand too.
   What catches it is comparing `name` against the served title and reading it. **A future
   automated product picker would need more than the brand check**, and this is the
   clearest remaining obstacle to declaring groups without a human reading each title.

8. **Both lexicons are gameable by an agent that knows they exist.** They catch the honest
   slip, which is the common case, and they make the basis of a choice legible a year
   later. They do not certify that a reason is sound. Mitigated only by refusing by name
   and never rewriting, so a refusal is visible rather than silently smoothed over.

9. **`post_collection` is a witness, not a lock.** Nothing prevents declaring a revised
   group after seeing tone. The mark is permanent and travels in the sidecar, which makes
   a late revision visible to anyone who looks and makes no difference to anyone who does
   not.

11. **The screener fetched the wrong companies' filings, and called them by the right
    companies' names.** SEC's ticker index is keyed on **symbol alone**, so a non-US venue
    matched a US company that happens to share the symbol: `EPA:EL` (EssilorLuxottica,
    Paris) resolved to `EL` (Estée Lauder, New York) and `EPA:BB` (Société BIC) resolved
    to `BB` (BlackBerry). Both fetched a real 10-K, both produced plausible-looking
    concentration evidence, and nothing in the output looked wrong — the entity name SEC
    returned was the only tell. Caught while re-checking pool counts for this entry, not
    by any check in the component.

    Fixed: the exchange is now tested against a US set *before* the symbol is looked up,
    so a venue outside it is never resolved mechanically. The two poisoned records were
    deleted from `pool_evidence.json` rather than corrected in place. No declared group
    was affected — neither company is in one — but **this is the defect class that would
    have been worst**: a wrong share of revenue attributed to the right company, carried
    into a declaration with a real SEC URL beside it. The lesson is the same as defect 1:
    the component's own checks passed, and only a cross-check against something it had
    not been asked about exposed it. `screen_pool.py` prints the entity name SEC returned
    for exactly this reason.

12. **The 0.60 floor is the weakest number here.** PLAN.md states the filter without one.
    0.60 admits Sonos at 0.777 and would admit a company at 0.61 whose other 39% nobody
    reviews. A stricter 0.75 would have excluded nothing declared here, which is itself
    evidence the floor is not currently doing much work — the real screening came from
    reading the filings.

### Known-good baseline

```bash
python3 .claude/skills/review-tone-peer-group/tests/test_declare_group.py   # 134 checks
python3 .claude/skills/review-tone-peer-group/scripts/declare_group.py verify
for g in energy-drinks insulated-drinkware wireless-speakers barbecue-grills \
         protein-shakes-and-bars gaming-headsets; do
  python3 .claude/skills/review-tone-peer-group/scripts/declare_group.py --group $g
done
```

---

## 2026-10-12 — Stage C: live review collection, two routes

Added `scripts/collect_reviews.py` and `scripts/capture_reviews.js`: fresh Amazon review
collection behind one interface, Route A (the user's logged-in session) and Route B (a
named commercial provider). Documented in `references/live-collection.md`. Replaces the
archived corpus extractor, whose data source — a snapshot frozen at 2023-09 — cannot
produce a series that starts today.

Built to `CONTRACTS.md` §2/§3/§4: invoked as `--group <group_id> [--company <slug>]`,
writes `data/<group_id>/<company_slug>/reviews.csv` and an append-only `batches.jsonl`,
reads `groups/<group_id>.json` and never writes it.

### What Amazon actually served, and what it means

Collected from two real products on `amazon.com`, signed in, 2026-10-11:

| | Logitech MX Master 3S | Hydro Flask 32oz |
|---|---|---|
| returned | 8 | 8 |
| page claims | 8,672 ratings | 30,986 ratings |
| coverage | 0.000923 | 0.000258 |
| dates descending | no (4 inversions) | no (3 inversions) |

- **`sortBy=recent` is ignored and the page offers no sort control at all.** Both
  products came back in an order that is recency-weighted but not recency-sorted.
- **Pagination is dead on that surface** — `pageNumber=2` returns the identical 8 reviews.
  The `/portal/customer-reviews/` path behaves the same and its "Load more" button is
  `visibility:hidden`, 0×0.
- **Coverage is ~0.1%**, against a *ratings* count, which is the wrong population: ratings
  include star-only ratings with no text that this pipeline can never sample.
- **`amazon.co.uk` requires its own sign-in.** Recorded as a block, not attempted.

The consequence, which is the most important line in this entry: **nothing collected
through Route A today is a time series.** Stage C can be satisfied while the data still
cannot support a trend claim. `status` says so explicitly whenever no batch in a group has
a verified recency sort.

### Decisions these findings forced

- **Sort is verified against the collected dates, not read off a label.** There is no
  label to read. A batch requested as `recent` whose dates are not descending is recorded
  `sort_verified: false` / `sort_produces_series: false`, and `--require-recency` refuses
  it. A label-based check passes this page silently, which is the failure CORE-PROMPT §4
  exists to prevent.
- **`claimed_total` carries a `claimed_total_basis`** (`reviews` / `ratings` /
  `unavailable`). Without it the coverage ratio is not comparable between two members of a
  peer group. Raised with the contract owner.
- **§1.3 is enforced mechanically.** `capture_reviews.js` hashes the review text in the
  browser; `capture` recomputes it over what reached disk and refuses the batch on any
  mismatch, so a paraphrase cannot enter the corpus undetected. The limit is stated rather
  than implied: the hash proves the file matches what the extractor saw, not that the
  extractor that ran was the repo's, so the extractor's own SHA-256 is recorded per batch.
  This check fired for real during development and caught a one-byte header bug.
- **Collected reviews are now committed** (`.gitignore`). The archived harness ignored
  `reviews.csv` because it was reproducible from a public corpus. A live batch is not
  reproducible at all — the page has already changed — so it is the only copy there will
  ever be.
- **First observation is canonical on re-collection.** `helpful_vote` grows between
  batches, and `score_reviews.py` treats one `review_id` keying two different rows as a
  hard failure; a naive append would eventually kill the scorer. Later observations of
  mutable fields go to `review_observations.jsonl`, so vote growth is not lost.
- **No `fiscal_quarter` column**, per CONTRACTS.md §2 — aggregation assigns periods.
  Consequence recorded: `score_reviews.py` exits loudly if ever run with a restricting
  `--window`.

### Verified

- `collect_reviews.py self-test` — 69 checks, offline, no page touched.
- **The handoff was run, not assumed:** `score_reviews.py` against the collector's actual
  output for both companies. 8/8 rows read and scored each, `review_id` joins 8/8 with no
  orphans. (Stub backend: this verifies the scoring path, not scores — its tone values are
  synthetic and its failure rate is injected.)
- Route B probed against all three providers with invalid credentials: apify 401,
  oxylabs 401, **rainforest 503 `"reviews request type is temporarily unavailable"`** —
  not an auth error, since the same key against `type=product` returns 401. Rainforest's
  reviews endpoint is down independently of credentials. Route B could not be exercised
  end to end: no provider token exists and no account was created (§9).

### Fixed in passing — two live stages were unimportable on `main`

Both left by the harness→monitor restructure:

- `fetch_sec.py` imported `screen_universe`, now archived. Stage B6 could not be imported
  at all. Inlined the two helpers it needed.
- `window.py` imported `pipeline_state`, also archived — which took `score_reviews.py`
  down with it, so the scorer could not load either. The import is now conditional:
  `--window full` still refused, `--window dev` does not restrict and says so loudly on
  every run, and it hard-exits if a `prereg/` directory exists while the module is
  missing. A window that parses and does not bind is worse than no window.

### Not done

- `groups/premium-everyday-carry.json` is a **hand-written fixture** for testing this
  stage against real ASINs. Its concentration evidence is a placeholder, so it does not
  satisfy stage G and no peer-relative reading may be taken from it.
- No tone number is computed anywhere in this stage, and none may be inferred from its
  output (§1.2).

## 2026-10-11 — peer groups: the `review-tone-peer-group` skill

First component of the live monitor. Takes a seed — a company, a brand or a product
category — and produces a **declared peer group**: companies selling substitutable
consumer products, anywhere in the world, with the specific products each will be tracked
by. Declared and frozen before any review is collected (CORE-PROMPT §2).

Added:

- `.claude/skills/review-tone-peer-group/scripts/declare_group.py` — stdlib only
- `.claude/skills/review-tone-peer-group/references/substitutability.md` — the test, the
  selection boundary, what continuity costs per category
- `.claude/skills/review-tone-peer-group/references/peer-group-contract.md` — the schema
- `.claude/skills/review-tone-peer-group/tests/test_declare_group.py` — 102 checks, no network
- `.claude/agents/peer-group-proposer.md` — the research subagent
- `data/peer_groups/` — three declared groups, below

Collects no reviews and scores no tone. Its output is the collector's input.

### The method

The script owns what must not be done in prose; the agent owns the judgement, recorded
with the reason it came to. Mirrors the division the archived
`scripts/score_eligibility.py` used, which worked.

**The script owns:**

1. *Completeness.* A member without brands, a tracked product, a reason naming what it
   sells, or a reporting calendar is not a member.
2. *The freeze.* `declare` writes `<id>.v1.json` plus a `.hash` sidecar and refuses to
   overwrite. A change is a new version carrying its reason and the sha256 of the version
   it supersedes. `verify` re-hashes every version and reports an edit in place as a break
   rather than repairing it — repairing would destroy the only evidence it happened.
3. *The order of operations.* Every version records how many rows
   `results/readings.jsonl` held for that group at freeze time. A version declared after
   tone was known is marked `post_collection: true` in the file and in the sidecar, and
   keeps the mark. The script cannot stop a late revision; it can stop a silent one.
4. *The selection boundary.* A reason that selects on performance, price or
   attractiveness is refused by name. A product justified by popularity rather than
   continuity is refused.
5. *Comparability.* Marketplaces, reporting calendars, currencies and private members are
   computed and recorded.

**The agent owns:** which companies sell substitutable products, which brands matter to
this group, which products will survive a year, and the reason in a sentence.

A subagent, `peer-group-proposer`, does the research and **has no access to `results/`**.
The agent that chooses the peers cannot read a tone number. That is the strongest
available form of "declared before collection": not a rule it is asked to follow but a
fact about what it looked at.

### Thresholds and judgement rules chosen

Each is a floor that stops an empty or inadmissible field passing, not a certificate that
the field is good. Stated so a later reader can disagree with the number rather than
guess at it.

| Rule | Value | Why this value |
|---|---|---|
| Members per group | ≥ 2, or exactly 1 with `--solo` + reason | §2. A solo member gets `peer_relative_reading: false` and every number from it must say so |
| `reason` length | ≥ 60 chars | A reason too short to name a product and a swap is not a reason |
| `reason` must name an owned brand | required | Forces a statement about what it **sells** rather than about the company. "A very large beverage company with global distribution" is true and refused |
| `continuity_reason` length | ≥ 30 chars | Same floor, lower: it is one clause, not a sentence |
| `continuity_reason` must assert something checkable | a year in 1950–2049, **or** a term from `CONTINUITY_ANCHORS` | Stops "a good product people like buying". A year is verifiable; the anchor terms (flagship, core line, permanent range, no successor) name a place in the catalogue |
| `PERFORMANCE_LEXICON` | 50 phrases, refused in `reason`, `solo_reason`, `continuity_reason` | The boundary the component exists to hold. Refused by name, never rewritten: rewriting hides that the judgement was made on the wrong basis |
| `POPULARITY_LEXICON` | 26 phrases, refused in `continuity_reason` | §2 chooses for continuity. A bestseller that is discontinued ends a series exactly as an obscure item does |
| Brand exemption from both lexicons | that member's own declared brands only | See defect 2 |
| ASIN | `^[A-Z0-9]{10}$`, unique across the whole group | One product cannot be two companies' |
| Product brand | must be one of the member's declared brands | |
| `title_at_declare` | must equal the title the marketplace served | Catches a transposed identifier; prose and ASIN are written in different moments |
| Unresolved product | blocks the freeze unless `--allow-unverified` | Refusing outright would tempt a swap for a product that happens to resolve, which is selection by availability. The count travels in the sidecar instead |
| `currency` | ISO 4217, native, no conversion | §5 |
| Cross-marketplace / mixed calendar / private member | **warned, never refused** | §2 asks for a global group. The facts are computed into the file so it cannot be charted without them being visible |

Lexicon phrases are matched on word boundaries over a dash-, slash- and
space-normalised string, so "best-seller", "Best Seller" and "p/e ratio" all reach their
entry while "sells", "value pack" and "price tier" survive. Phrases rather than bare
words wherever a bare word has an innocent use — a reason is *supposed* to say what a
company sells.

### Verified end to end on three real seeds

Every ASIN below was resolved live against the marketplace recorded, and the title shown
is the one the page actually served.

**`carbonated-soft-drinks`** — seed: category, the clean case. All three US registrants;
EDGAR resolved all three calendars mechanically and caught PepsiCo's 52/53-week year
ending **26 December**, not 31 December. No comparability notes at all: one marketplace,
one calendar, one currency.

| Company | Venue | Calendar | ASIN | Served title |
|---|---|---|---|---|
| The Coca-Cola Company | NYSE:KO | quarterly USD, FY 1231 | B01KHRNMQ4 | Coca-Cola Bottle, 12 Ounce, Pack of 24 |
| PepsiCo, Inc. | NASDAQ:PEP | quarterly USD, FY 1226 | B00FCMBLL8 | Pepsi, Bottles, 16.9 Fl Oz (Pack of 6) |
| Keurig Dr Pepper Inc. | NASDAQ:KDP | quarterly USD, FY 1231 | B0BR8FCGM5 | Dr. Pepper Soda, 20 oz Bottle - Pack of 12 |

**`anc-over-ear-headphones`** — seed: category, the global case. Five members, five
countries of domicile, four currencies, three reporting cadences, one private company.
All five products on amazon.com, so no cross-marketplace problem. EDGAR resolved Apple
alone (FY ending **26 September**) and explicitly left the other four to the agent rather
than guessing.

| Company | Venue | Calendar | ASIN | Served title |
|---|---|---|---|---|
| Sony Group Corporation | TSE:6758 | quarterly JPY, FY 0331 | B0F3PQHWTZ | Sony WH-1000XM6 … Black |
| Apple Inc. | NASDAQ:AAPL | quarterly USD, FY 0926 | B0DGJC52FP | Apple AirPods Max … |
| Bose Corporation | private | none | B0FDKR293G | Bose QuietComfort Ultra … (2nd Gen) |
| Sonova Holding AG | SIX:SOON | **half-yearly** CHF, FY 0331 | B0B6GHW1SX | Sennheiser Momentum 4 … Black |
| Samsung Electronics Co., Ltd. | KRX:005930 | quarterly KRW, FY 1231 | B0DWTD2D4M | JBL Tour One M3 … (Mocha) |

Samsung is in the group through Harman/JBL and Sonova through Sennheiser's consumer
division — the parent that reports, not the brand on the box. Sonova is the §5
half-yearly European reporter: H1 to 30 September, FY to 31 March, no quarterly revenue.

**`energy-drinks-global`** — seed: category, declared deliberately to find out what the
contract lets through. It is admissible under §2 and a **poor instrument**, and the script
now says so in four lines rather than leaving it to be discovered after charting. See
defect 3.

| Company | Venue | Calendar | ASIN | Marketplace |
|---|---|---|---|---|
| Suntory Beverage & Food Limited | TSE:2587 | quarterly JPY | B001LION9E | **amazon.co.uk** |
| Monster Beverage Corporation | NASDAQ:MNST | quarterly USD | B01MQX4P7V | amazon.com |
| Red Bull GmbH | private | annual statutory only | B006O3ASKE | amazon.com |

### Defects found

1. **The availability check called every in-stock product unavailable.** Found on the
   first live run: five flagship products, all in stock, all classified `unavailable`. An
   Amazon product page embeds a localisation table carrying the literal string
   `"Currently unavailable."` on *every* page, in stock or not, as the caption the variant
   selector would show if a colour were out of stock. A whole-page substring scan
   therefore matched everywhere. Fixed by stripping `<script>` and `<style>` bodies before
   any marker is looked for, and reading availability from the `#availability` buy box.
   Pinned by a regression test that puts the string inside a `<script>` and asserts
   `resolved`. **This is the defect to remember**: the check had passed its own unit tests
   on synthetic HTML, and only live data showed it was inverted.

2. **The performance lexicon refused a brand name.** `Momentum` is Sennheiser's headphone
   line and `momentum` is a performance word, so the fourth member of the headphone group
   was refused for naming the product it sells. Fixed with a narrow exemption: a phrase
   that is one of *that member's own declared brands* is not a hit. The exemption cannot
   be used to smuggle a performance word past the check, because the declared brands are
   themselves checked against the titles the marketplace served.

3. **A group can be admissible and still be a bad instrument, and nothing caught it.**
   `energy-drinks-global` passed the contract clean while mixing amazon.co.uk with
   amazon.com. Amazon's reviewer populations are national, so a peer-relative tone gap
   across those is partly a gap between British and American shoppers and partly a
   language difference, before any company difference. Added the computed `comparability`
   block — marketplaces, calendars, currencies, members with no public reporting — printed
   at `check` and `declare` and stamped into the frozen file. **Warned, not refused**: a
   global group is what §2 asks for, and refusing would push the choice back to the home
   market. The remaining weakness is that nobody is forced to act on the warning.

4. **Grocery ASIN continuity is worst exactly for the core SKU.** The flagship
   Coca-Cola 12-can pack is re-listed under fresh ASINs repeatedly; the ASINs that survive
   a decade are odd formats and legacy variants. So choosing for continuity in
   fast-moving grocery pulls *away* from the flagship pack. Not fixed, because it is a
   property of the marketplace: the three soft-drink products are a 12 oz glass 24-pack, a
   16.9 oz PET 6-pack and a 20 oz PET 12-pack. All three are the regular flavour in a
   bottle multipack, and the format mismatch is on record rather than solved. Packaging
   and shipping complaints differ by format, which the tone scorer's
   `seller_or_shipping_only` flag mitigates but does not remove.

5. **An electronics ASIN lives about three years.** One headphone model holds one ASIN for
   its life, which is far better than grocery, but a generation change ends the series.
   Handled by preferring the current generation early in its life — WH-1000XM6 over XM5,
   Tour One M3 over M2 — which is the clearest case where continuity and accumulated
   review volume point in opposite directions. Unfixable in general: in roughly three
   years these series end and are recorded as ended, never swapped for a successor.

6. **Accessory listings crowd out the first-party product.** Searching amazon.com for
   `JBL Tour One M3 Black` returned fourteen results, every one a third-party ear pad,
   case or headband. The brand check does not catch this, because the accessory's title
   carries the brand too. What catches it is comparing `title_at_declare` against the
   served title and reading it. A future automated picker would need more than the brand
   check.

7. **Both lexicons are gameable by an agent that knows they exist.** They catch the honest
   slip, which is the common case, and they make the basis of a choice legible to a reader
   a year later. They do not certify that a reason is sound. There is a second-order risk
   that a refusal teaches evasive prose rather than a better reason; mitigated only by
   refusing by name and never rewriting, so the refusal is visible rather than silently
   smoothed over.

8. **`post_collection` is a witness, not a lock.** Nothing prevents declaring a revised
   group after seeing tone. The mark is permanent and travels in the sidecar, which makes
   a late revision visible to anyone who looks — and makes no difference to anyone who
   does not.

9. **Carried a tool change forward as v2 rather than editing v1.** The comparability block
   was added after the first two groups were already frozen. Rather than edit two frozen
   files, both were revised to v2 with the reason recorded and an empty
   `member_diff_from_previous` — which is itself the useful signal: the revision changed no
   member. Noted because it is the first real exercise of the revision path, and because
   the alternative, deleting and re-declaring, was the tempting one.

### Known-good baseline

```bash
python3 .claude/skills/review-tone-peer-group/tests/test_declare_group.py   # 102 checks
python3 .claude/skills/review-tone-peer-group/scripts/declare_group.py verify  # 5 versions
```

## 2026-10-21 — Backtest: the signal loses to its base rate

Scored Traeger and Weber's full available review history (`data/bbq-backtest/`, 1,548
reviews at 50/quarter, $1.0216) and ran the §4 test over every quarter where tone and
revenue both exist.

S1 hit 5/15 (33.3%), S2 6/15 (40.0%), against a 66.7% always-negative base rate. Both
sit in the bottom tail of their own 2,000-replicate shuffled-date null (1st and 4th
percentile). Recorded in `results/backtest-traeger-tone-v1.md` as a failure.

Reported as a backtest, never as the prereg's held-out test: the author had seen the
revenue outcomes for all 15 quarters before the scores were read. That contamination
points toward flattering the signal, which is why the negative result carries weight.

The inverted signal is not adopted. §5 forbids re-specifying against the quarters that
killed the hypothesis, and inverting would merely recover the base rate.

Window is 15 quarters, not 20: review history reaches 2016 but Traeger listed in 2021,
so EDGAR holds no earlier quarterly vintage. More reviews cannot extend it.

## 2026-10-22 — Universe screen and the per-quarter floor gate

Widened the reachable pool before freezing `prereg/panel-tone-v2.md` §2, which fixes
membership permanently. Reachable listed companies went from 5 to 18.

`data/_route-tests/universe-screen-2026-10-22.json` — brand site -> review platform ->
key, then catalogue depth and reach. Most brand sites refuse a plain GET or render the
widget from JS, so probing the Bazaarvoice CDN directly by client name turned 1 hit into
22. New failure mode: Generac's deployment serves 28,145 "products" that are electrical
contractors; it passes every numeric gate and only reading the names catches it.

`data/_route-tests/quarters-gate-2026-10-22.json` — the 30-text-bearing-reviews-per-
quarter floor, measured by sampling each product's date-to-offset curve rather than
exhausting routes. **17 unspent listed companies clear a 12+ quarter consecutive run,
totalling ~500 company-quarters above the floor.**

Validated against the control: Traeger's actually-collected corpus has 30 clearing
quarters and a 28-quarter run; the gate estimated 31 and 31.

Four corrections to my own work, recorded in the files rather than quietly fixed:

- Two passkeys (Olaplex, then Traeger) were written from nothing instead of derived.
  Both returned empty catalogues, which is the only reason they were caught — and the
  Olaplex one caused the screen to reject one of its strongest candidates.
- Catalogue-wide recency was first attempted with an unfiltered `reviews.json` query,
  which Bazaarvoice answers with zero rows. Every brand read EMPTY, including Toro.
- Reach and recency were first read off each brand's single top product, which is often
  discontinued. Across the top six, Purple is 1 day stale rather than 206, BowFlex 8
  rather than 554.
- The gate was described as a lower bound. It is not: it samples the six most-reviewed
  products deployment-wide, which a declared family set need not contain. The control
  shows it runs slightly high.

Also: recency is the wrong gate for v2, which tests on existing history. GoPro, Sleep
Number, Deckers and Solo Brands were marked down for staleness and are fully usable for
a historical panel. Recency gates only the forward cadence.

And a second instance of the Generac problem, inside data already collected: one product
the gate picked for Traeger is `3-2-1-baby-back-ribs`, a recipe page. Traeger pools
recipe reviews with grill reviews. The seven declared families exclude them, but nothing
in the family-selection rule requires that. Recorded as a gap in CONTRACTS.md §1.

## 2026-10-26 — The panel has 386 testable company-quarters across 15 companies

Pulled point-in-time EDGAR revenue for 20 CIKs into `data/panel-v2/` and intersected it
with the de-duplicated review depth. Recorded in
`data/_route-tests/panel-testable-2026-10-26.json`.

A quarter counts as testable only if tone clears the 30-text-bearing-review floor at Q
and at each of Q−1..Q−4, and an original-vintage revenue figure exists for Q and Q−4.
Tone and revenue join on the calendar quarter of `period_end`, so offset fiscal years
still align in time.

**15 companies, 386 testable company-quarters.** Up from the 60–100 the v2 draft assumed.

The SEC contact in `SEC_USER_AGENT` was the user's own name and email, used with their
explicit permission and sent only to data.sec.gov, as EDGAR's fair-access policy
requires. `fetch_sec.py` refuses to invent one.

Also found, and recorded rather than patched:

- **Pooling was severe and inflated numbers I had already reported.** Products with
  identical review counts return identical review-id sets: Traeger's Pro 780 and Pro 575
  share one set of 1,215 (Jaccard 1.00), eight Atkins Endulge products share one set of
  3,415, twenty products collapsing to three representatives. The universe screen's
  "pooled reviews" column counted the same review up to six times.
- **The gate's earlier validation was weaker than stated.** 31 estimated vs 30 actual
  clearing quarters for Traeger validated the date-axis sampling, not the magnitudes — a
  quarter far from a floor of 30 stays on the same side of it when its count is
  multiplied. After de-duplication the control still reads 31, so the conclusion holds,
  but it held for a reason that had not been checked.
- **Two delisted companies are deliberately kept in**: BowFlex (Chapter 11, 2024) at 47
  quarters and Olaplex at 17. A survivors-only panel would be biased, and both have
  intact filings and review history.
- **Toro, BowFlex and Spectrum supply 35% of the testable quarters.** The
  leave-one-company-out test in §4 is load-bearing, not ceremony.
- **SharkNinja drops out at 2 quarters, and it is a data limit not a bug.** EDGAR
  companyfacts holds only four quarterly revenue facts for CIK 0001957132 despite its
  2023 listing; no other revenue tag carries quarterly durations. Solo Brands drops out
  at 4.

Gates still open before §2 can be frozen: revenue concentration per filing (expected to
demote Garmin, Spectrum and Hamilton Beach), and a family-selection rule that rejects
non-product catalogue entries — Traeger's catalogue holds a recipe page with 964 reviews
and Olaplex a "Removed Products Reviews" bucket with 8,928.

## 2026-10-26 — Concentration gate: the panel halves, 386 → 203 quarters

Read each panel company's own latest 10-K via EDGAR's rendered R-files. Figures and
their source URLs are in `data/_route-tests/concentration-gate-2026-10-26.json`.

**8 companies pass, 203 testable quarters.** Two more (GoPro, Honest) are unverified
because their filings do not split revenue the way the measured products require, and
no share was estimated for them. Five fail.

| | share | |
|---|---|---|
| Toro | **0.190** | Residential $858.3m of $4,510.4m — the reviews are 22-inch walk-behind mowers; Professional is $3,561.0m |
| Peloton | **0.315** | Connected Fitness $770.4m of $2,446.0m — the reviews are bikes; Subscription is 68.5% |
| Spectrum | **0.411** | HPC $1,153.7m of $2,809.0m, and Remington is one brand inside HPC |
| Cricut | **0.538** | Products $381,381k of $708,780k; Platform subscription is the rest |
| YETI | **0.581** | Drinkware $1,085,838k of $1,868,494k — fails by 1.9 points |

What the failures share: the reviewable consumer item is not what drives the revenue.
Toro sells to golf courses, Peloton sells subscriptions, Cricut sells a platform,
Spectrum sells pet and garden goods under other brands. That is confound 3 in
`prereg/panel-tone-v2.md`, and it removed the two largest contributors to the panel.

The 0.60 floor is called the most arguable constant in `CONTRACTS.md`, and two results
land within two points of it in opposite directions — Garmin passes at 0.609, YETI fails
at 0.581. Neither is a clean call and both are recorded as such.

**New concentration risk:** BowFlex is now 47 of 203 surviving quarters (23%), and its
revenue ends 2023Q4 because of the Chapter 11. Leave-one-company-out matters more after
this gate than before it.

## 2026-10-26 — Family selection now refuses catalogue entries that are not products

`CONTRACTS.md` §1 required a product's identifier, name, brand, continuity reason and
verification record, but never that the entry be a **product**. Three live entries
measured on 2026-10-22 are not, and all three clear any review-count floor:

| entry | reviews | what it is |
|---|---|---|
| Traeger `3-2-1-baby-back-ribs` | 964 | a recipe |
| Olaplex `RemovedProductsReviews` | 8,928 | reviews swept out of delisted products |
| Generac `AMBROSE ELECTRIC` + 28,144 | thousands | electrical contractors |

Generac's deployment passed every numeric gate in the universe screen; only the product
names gave it away. Olaplex is now in the v2 panel, so this was live rather than
hypothetical.

`declare_group.py` gains `NON_PRODUCT_LEXICON`, `ENTITY_SUFFIX_RE`,
`words_of_identifier()` (camel case has to be split before a lexicon can read
`RemovedProductsReviews`) and `_validate_product_subject()`, checked over the declared
name, the served title and the identifier.

**What it does not do, stated in the contract rather than discovered later.** An
accessory or spare part is also not the product whose tone is wanted and is invisible
here — Spectrum's most-reviewed entries are replacement shaver screens. Of Generac's six
recorded dealer entries it catches five, missing `AMBROSE ELECTRIC` for having no
corporate suffix. The suffix list deliberately excludes bare `co`, `company`, `services`
and `limited`.

Tested per §5 with a case that trips each new refusal site, and with the real
near-misses that must still be allowed: Toro's "Electric Start" mower, Olaplex's "BOND
REPAIR STARTER SET", Honest's `diaper-box-subscription`, YETI's replacement lid, a
"Limited Edition" product and a rib rack, which is a product and not a recipe. The known
`AMBROSE ELECTRIC` gap is itself a test, so tightening the guard fails a test that names
the comment to update. Guard-coverage audit: 96 refusal sites, 0 never tripped. All 11
existing group files revalidate with zero findings from the new guard.

## 2026-11-05 — First held-out quarter arrives, and yields no testable point

Traeger filed FY2026Q3 on **2026-11-05** (accession `0001628280-26-070415`, 36-day lag),
the first quarter covered by `prereg/traeger-tone-v1.md` (sha256 `fa1f375d…`, verified
before this run). Revenue **$74,682,000** against the frozen seasonal-random-walk
comparator of FY2025Q3's **$125,396,000**: surprise **−$50,714,000**, **−40.44%**.

**The outcome side landed. The signal side does not exist.** The run brief stated that
FY2026Q3's signal "is already recorded" and should be read from `quarters.csv`. It is
not there, and this entry exists mainly to say so.

`quarters.csv` does record FY2026Q3 `tone_mean = −0.944444`, the lowest in the series
and the value prereg §0 declares was seen before freezing. But `tone_mean` is not S1's
input. S1 is `tone_within(Q) − mean(tone_within, prior 4)`, and FY2026Q3's
`tone_within`, `baseline_prior4` and `signal` are all blank, by a chain that is working
as designed:

- **FY2026Q2 collected 26 reviews against a floor of 30** → `sufficient=false`.
- `aggregate.py` computes the decomposition only on **adjacent sufficient pairs** and
  refuses to bridge a gap — "interpolating one is forward fill by another name".
- So `tone_within(FY2026Q3)` is null, and the signal built on it with it.

`manifest.json` from the 2026-10-20 run records `quarters_with_signal: 4` — FY2025Q2,
FY2025Q3, FY2025Q4, FY2026Q1. **FY2026Q3 is not one of them.** S2 falls with S1, though
Weber's own FY2026Q3 signal is present at `+0.622757`. No shuffled-date null was run,
because §4 attaches one to an evaluation and there is none.

**Evaluable held-out points: 0 of 8.** One held-out quarter has elapsed and produced no
agreement record. Recorded in `results/heldout-traeger-tone-v1.md`.

### What was deliberately not done

The gap is a collection shortfall in FY2026Q2, not a failure of the hypothesis, and it
is closeable by backfilling FY2026Q2-dated reviews. That would resample a past quarter
*after* seeing the outcome, and CORE-PROMPT §4 makes the cadence the instrument; prereg
§5 forbids re-specifying against the held-out window. Nothing was adjusted, re-derived
or substituted — in particular the 4 November earnings *release* figure was not used in
place of the filed one, since §3 requires original vintage at the EDGAR `filed` date.

**A gap in the prereg, reported rather than resolved:** it does not say whether an
unevaluable held-out quarter consumes one of the 8. That is a decision for the author,
and making it here after seeing the quarter is exactly the move §5 exists to prevent.

### Figures that did not reconcile, all reported

The base rate of a negative surprise now stands at **11/14 = 78.6%** on this dataset
(10/13 = 76.9% excluding the held-out point). The brief cited 69% of 16 quarters;
`results/backtest-traeger-tone-v1.md` reports 66.7% of 15 on the deeper
`data/bbq-backtest/` panel. Three panels, three denominators, same direction: the free
baseline is high.

Exploratory history on this dataset is **S1 2/3, S2 1/3**, not the 2-of-4 the brief
cited — FY2025Q4 carries a signal but has no revenue comparator, because 10-Qs do not
report a fourth quarter. The backtest's 15-quarter version remains S1 5/15, S2 6/15.

### The §6.1 confound travels with this point

`F12 FY2026Q3: verified share 0.00 vs 0.33 over the prior 3 quarters`. Verified-purchase
share is **0%** against **33%** over the prior three sufficient quarters; Weber's is
100% in the same quarter. The lowest tone reading in the series is also the quarter in
which the reviewer population most obviously changed. The brief called that a
prior-four-quarter mean; the flag spans three, because FY2026Q2 is excluded by the same
floor that broke the signal.

No buy, sell, hold, target, position size or allocation follows, here or anywhere else
(CORE-PROMPT §1.1, prereg §7).

## 2026-12-25 — Correction: the Traeger backtest used the wrong tone column

The 2026-10-21 backtest computed S1 and S2 from `tone_mean`. The prereg defines them on
`tone_within`. Recomputed by `results/backtest_traeger_corrected.py` on the same 15
quarters: **S1 8/15, S2 7/15**, against 10/15 for always-negative; Spearman +0.21
(p = 0.46) and +0.06 (p = 0.83).

Still no evidence of a signal. Withdrawn: the 5/15 and 6/15 hit rates, the 1st and 4th
percentile claims, and the post-hoc negative association (-0.51, -0.54) that motivated a
secondary test in the v2 draft. `prereg/traeger-tone-v1.md` is unchanged and the held-out
count stays at 0 evaluable points of 8.

## 2026-12-25 — v2 draft: tone column named, one-sided negative test removed

`prereg/panel-tone-v2.md` (still a draft, not frozen):

- The tone input is now the `signal` column of `quarters.csv`, exactly as `aggregate.py`
  writes it. `tone_mean` may not be substituted.
- The one-sided negative test is gone. It rested on a pattern produced by the wrong
  column. The primary test stays two-sided. Specifications remain 6, now itemised.

Consequence: a non-blank `signal` needs six consecutive quarters above the review floor.
The panel counts of 2026-10-26 (386, then 203 after the concentration gate) required only
five, so they overstate the testable quarters and need recounting before freezing.

## 2026-12-25 — Panel recount: 188 usable quarters at L=0, 192 at L=1

`data/_route-tests/usable_quarters.py`, results in `data/_route-tests/usable-quarters/`.
Replaces the 203 of 2026-10-26, which it differs from in four ways: `signal` needs six
consecutive quarters above the floor, not five; review ids are counted rather than
estimated from sampled dates; up to 40 catalogue entries are read per brand, not 20; and
Simply Good Foods is one company with one revenue series, where Quest and Atkins had been
counted as two sets of observations.

| company | 2026-10-26 | L=0 | L=1 |
|---|---|---|---|
| BowFlex | 47 | 46 | 47 |
| e.l.f. | 27 | 37 | 38 |
| Simply Good Foods | 40 | 28 | 28 |
| Purple | 26 | 26 | 26 |
| Garmin | 21 | 22 | 23 |
| Olaplex | 17 | 15 | 16 |
| Hamilton Beach | 13 | 12 | 13 |
| WD-40 | 12 | 2 | 1 |
| total | 203 | 188 | 192 |

WD-40 was checked against a full read of its 55-entry catalogue: no quarter changed side
of the floor. Its reviews arrive in bursts with thin quarters between.

Limits: product families are not declared yet, and a declared set may hold fewer reviews
than the 40 entries read here. Revenue is the October pull, so any later filing is
missing. In 16 of the 188, the quarter's revenue is known only from a later filing's
prior-year comparison. No review was scored.

## 2026-12-25 — v2 draft: seven companies, 186 quarters, circular-shift null

`prereg/panel-tone-v2.md` (still a draft): the original four companies are replaced by the
seven that pass both depth and concentration. WD-40 is left out at 2 usable quarters. YETI
goes out on concentration and because its reviews had already been scored in an earlier run,
which the old draft did not notice.

The chance comparison is now a within-company circular shift. On synthetic tone
(`data/_route-tests/null_method_check.py`) the old free shuffle called 0-1% significant at
a nominal 5% and missed more real links; the shift called 4-5%. The old method was too
strict, not too lenient. No review of the seven has been scored.
