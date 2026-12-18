# Coca-Cola vs Pepsi z-score pairs trade (Hard Numbers)

- **Type:** pairs / statistical arbitrage
- **Source:** "Pairs Trading, Backtested: Coke vs Pepsi $209, Cash $228" by **Hard Numbers**, https://www.youtube.com/watch?v=h22vkvEll1A (uploaded 2026-11-09)
- **Transcript:** auto-captions (English), read in full. **On-screen frames** were checked at 01:30–02:54, including the slide "the z-score rule, in code" (02:54).
- **Spec quality:** **YES**. All nine fields are given. The fill timing comes from the creator's own variant test; see Gaps.
- **Creator's verdict:** it tied cash over 30 years and lost to cash after 2010. It works as a hedge, not as an edge.

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | **A = Coca-Cola (KO), B = Pepsi (PEP)**, **daily** total-return prices from Yahoo, Feb 1993 to 6 Nov 2026. The same rule was run on 18 "famous pairs". | screen and spoken |
| 2 | Session & hours | Daily closes. The base case **trades at the same close as the signal**. "Trading a day late" is tested separately as a trap and gives $186 instead of $209. | spoken. The US close time is an exchange fact, not from the video. |
| 3 | Entry | **beta = cov(logA, logB, 60) / var(logB, 60)**; **gap = logA − beta·logB**; **z = (gap − mean(gap, 60)) / std(gap, 60)**. If **z > 2: short A, buy B**. If **z < −2: buy A, short B**. | screen (02:54) |
| 4 | Profit exit | **Close when \|z\| < 0.5.** | screen |
| 5 | Stop | **None.** The coded rule shown on screen has no stop. | screen |
| 6 | Position sizing | **Each $1 of account = 50¢ long + 50¢ short, held as shares.** The position is not rebalanced daily; the creator calls a daily 50/50 reset a backtest bug. | screen and spoken |
| 7 | Positions at once | One pair position. | spoken |
| 8 | Filters | None. Idle cash earns the 3-month T-bill (FRED). | screen |
| 9 | Data | Daily total-return prices for both stocks and the 3-month T-bill. Cost: **5 basis points on every dollar traded.** | screen |

## Lookahead check
- z uses the 60-day statistics up to and including today, and the trade fills at today's close. That is valid only as a market-on-close order: the close is needed both to compute the signal and to fill it.
- The creator's own "a day late" variant ($186) is the version without lookahead.

## Gaps and notes (marked, not filled)
- **Fill timing.** "Same close" comes from the creator calling "trading a day late" a trap tested separately. It is not written in the code slide.
- **The hedge is not beta-weighted.** Beta builds the spread, but the position is dollar-neutral (50/50). That is how the creator sized it; it is noted here, not changed.
- **Survivorship.** The creator flags that free data covers only companies still trading. That matters for the 18-pair set, less for KO/PEP.

## Creator's claims
- Quote: "$100 became 209, interest on the cash included. Treasury bills alone, 228."
- Other claims:
  - 116 trades, 50.0% winners, Sharpe over cash 0.00, worst fall −21.6%.
  - 18 pairs: 10 ended above zero; none reached Sharpe 0.5.
  - Sharpe was positive before 2010 and negative after.

## Evidence
- The creator's own code.
- Costs are charged.
- The test is split into before-2010 and after-2010 periods.
- A 24-variant parameter grid is reported, including how the best in-sample setting ranked out of sample.

## Selling
Nothing seen. The channel appears to use AI narration.
