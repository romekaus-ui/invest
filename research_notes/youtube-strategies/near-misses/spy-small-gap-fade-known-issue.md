# SPY small-gap fade, first hour (KNOWN ISSUE)

- **Type:** gap fill
- **Source:** "'Gaps Always Fill' - I Backtested It on 16 Years of S&P 500 Data" by **KNOWN ISSUE**, https://www.youtube.com/watch?v=S08cufT-FgQ (uploaded 2026-11-21)
- **Transcript:** auto-captions (English), read in full. The description lists the rules, "fixed before any result was computed".
- **Spec quality:** **NO**. Missing: the fill price on the 2nd bar, position sizing, and the time zone (implied ET, not stated).
- **Creator's verdict:** it loses (profit factor 0.91).

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **SPY, 5-minute bars**, Jan 2010 – Sep 2026. Also checked on the S&P 500 index at 1-minute, 2024–2026. | spoken and description |
| 2 | Session & hours | Gap = yesterday's close to the **09:30 open**. **Exit at 10:30** if neither the target nor the stop is hit. **GAP: time zone not stated** (implied US Eastern). | spoken |
| 3 | Entry | Gap between **0.05% and 0.30%**. **Fade it on the second 5-minute bar**: sell a gap up, buy a gap down. **GAP: whether the fill is at the 2nd bar's open (09:35) or its close is not stated.** | spoken and description |
| 4 | Profit exit | **Target = yesterday's close.** Time exit at 10:30. | spoken |
| 5 | Stop | **The same distance as the target, on the other side** of the entry. | spoken |
| 6 | Position sizing | **GAP.** Not stated. Results are given as profit factor and win rate only. | — |
| 7 | Positions at once | One per day (a single instrument with at most one gap a day). This is implied by the design, not stated. | — |
| 8 | Filters | Gaps outside 0.05–0.30% are skipped. Gaps that filled before entry was possible are dropped (312 of 1,687). | spoken |
| 9 | Data | SPY 5-minute OHLC and the prior close. Cost: 0.01% of price per round trip, stress-tested at 0.03%. | description |

**Lookahead check:** the gap is known at 09:30, and entry comes on a later bar. No lookahead. Dropping gaps that "filled before entry was possible" is realistic.

**Claims.**
- Quote: "the win rate, 49.5% Profit factor, 0.91".
- Other claims:
  - 1,375 trades: 501 hit the target, 492 the stop, 382 the time exit.
  - Profitable in 5 of 17 years.
  - At triple costs, profit factor 0.69. On the index at 1-minute, profit factor 0.85.
  - Against random direction, the fade beat the coin 18 of 20 times, but both lost money.

**Evidence:** rules fixed in advance, a random-direction control, and a variant grid (half stop, double stop, longer holds), all reported.

**Selling:** nothing.
