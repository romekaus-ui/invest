# Bollinger(100) breakout and "20% Flipper" on US stocks (Critical Trading)

- **Type:** trend following (two strategies)
- **Source:** "Algo Trading Strategies: Trend Following (2 Strategies w/Backtest Results)" by **Critical Trading**, https://www.youtube.com/watch?v=FdU3q1wspbk (uploaded 2021-02-13)
- **Transcript:** auto-captions (English), read in full. **On-screen frames** were checked at 02:12–03:30, 06:48–07:20 (rule slides) and 09:00–10:30 (backtest reports).
- **Spec quality:** **NO**. The rule slides filled the stop (**20-day ATR × 2**). Still missing: **position size per stock** and **entry and exit fill timing** (the signal close or the next open).

Both strategies are daily, long only, and run from the beginning of 2002 to the end of 2020.

## Strategy A: Bollinger Bands Breakout

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **S&P 500 member stocks**, **daily**. | spoken |
| 2 | Session & hours | Signals on the daily close. **GAP: whether fills are at that close or the next open is not stated.** | — |
| 3 | Entry | **"Buy: stock closes above top Bollinger band (SD3), calculated over 100 days."** | screen (rule slide) |
| 4 | Profit exit | **"Sell: stock closes below bottom Bollinger band (SD1), calculated over 100 days."** | screen |
| 5 | Stop | **"Basic stop-loss of 20-day ATR multiplied by 2."** The reference price (entry or close) is not on the slide. | screen |
| 6 | Position sizing | **GAP: not shown.** The reports show initial capital of 50,000. | screen (report) |
| 7 | Positions at once | **"10 stocks max, ranked based on their 3-month historical volatility."** Spoken: the lower the volatility, the higher the rank. | screen and spoken |
| 8 | Filters | **"Index filter: S&P500 above its 200-day moving average"** (spoken: simple MA, checked at entry). | screen and spoken |
| 9 | Data | Daily OHLC for S&P 500 members and the index. Transaction costs were charged (1,039.46 in the report); the rate is not shown. | screen |

## Strategy B: 20% Flipper

Same as A except for these rows:

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument | **Russell 3000 member stocks**, daily. | spoken |
| 3 | Entry | **"Buy: stock 20% up from its lowest low of past 50 days."** | screen |
| 4 | Profit exit | **"Sell: stock 20% down from its highest high of past 50 days."** | screen |
| 8 | Filters | **"Index filter: Russell 3000 above its 200-day moving average."** | screen |

## Lookahead check
- All conditions use completed daily bars, so there is no lookahead.
- The 50-day high and low windows count from entry. "Highest high of past 50 days" for the exit is computed over the last 50 days, not since entry; that is what the slide says.
- **Survivorship:** whether historical index membership was used is not stated.

## Creator's claims
- About 50% winners, with average winners more than 3× average losers.
- The reports on screen (initial capital 50,000):

| Strategy | Ending capital | Annual return | Trades | Max drawdown (spoken) |
|---|---|---|---|---|
| Flipper | 292,984 | 9.75% | 116 | about 26% |
| BB breakout | 260,066 | 9.06% | 292 | about 21% |
| S&P 500 buy-and-hold | 162,643 | — | — | — |

## Evidence
On-screen AmiBroker-style reports and equity curves. In-sample, 2002–2020.

## Selling
The Critical Trading flagship programme, signals and webinars.
