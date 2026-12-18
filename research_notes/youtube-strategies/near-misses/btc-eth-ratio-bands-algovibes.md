# BTC/ETH ratio band rotation (Algovibes)

- **Type:** pairs / ratio mean reversion
- **Source:** "Can This BTC/ETH Pair Trading Strategy Beat Buy-and-Hold? (Python Backtest)" by **Algovibes**, https://www.youtube.com/watch?v=YB45lDG3FTc (uploaded 2024-11-30)
- **Transcript:** auto-captions (English, original), read in full. The code is narrated line by line.
- **Spec quality:** **NO**. Missing: the daily bar's close time and time zone (crypto trades 24/7). Fees and slippage are explicitly excluded.

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **BTC/ETH ratio** R = BTC-USD ÷ ETH-USD, **daily adjusted close** (yfinance), from 2023. | spoken |
| 2 | Session & hours | 24/7 market, one value per day. **GAP: the daily close time and time zone are not stated.** | — |
| 3 | Entry | If holding ETH and **R < lower band** (30-day rolling mean of R **minus 1 SD**), **convert the whole ETH balance to BTC** at R. | spoken |
| 4 | Profit exit | If holding BTC and **R > upper band** (30-day rolling mean **plus 2 SD**), **convert all BTC back to ETH**. The bands are deliberately asymmetric. | spoken |
| 5 | Stop | None in the code shown. | spoken |
| 6 | Position sizing | **100% of balance.** Start with 1 ETH; performance is measured in ETH. | spoken |
| 7 | Positions at once | One (either all ETH or all BTC). | spoken |
| 8 | Filters | None. | spoken |
| 9 | Data | Daily BTC and ETH closes. | spoken |

**Lookahead check:** the bands include today's R, and the trade fills at today's R. That is only valid as a **trade-at-the-close** rule. With next-day fills the result may differ; the video does not test that.

**Claims.**
- Quote: "more than 100% profit on that strategy". Buy-and-hold is said to be about 80%.
- The final balance is stated as both "2.31" and "2.131" ETH, which contradict each other.
- No trade count, drawdown or costs are given.

**Evidence:** a single in-sample run, about 2 years, with no costs.

**Selling:** a course (pythonforfinance.info) and paid channel membership for the notebook.
