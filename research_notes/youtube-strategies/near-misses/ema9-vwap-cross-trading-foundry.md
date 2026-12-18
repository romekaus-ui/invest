# 9 EMA / VWAP cross with 21 EMA filter (The Trading Foundry)

- **Type:** VWAP / moving-average cross
- **Source:** "9 EMA + VWAP Strategy Backtest: We Tested the Viral Setup on 1,152 Trades" by **The Trading Foundry**, https://www.youtube.com/watch?v=VdTsnT7RK9g (uploaded 2026-12-15)
- **Transcript:** auto-captions (English), read in full. **On-screen frames** were checked at 00:50, 01:14, 01:25, 02:40, 02:47, 02:55 and 03:02.
- **Spec quality:** **NO**. Missing: the "average candle" lookback, the VWAP reset time and time zone, the end-of-session rule, concurrent positions, and the per-market cost.
- **Creator's verdict:** "no, not after costs" on 5-minute. Maybe worth a closer look on 15-minute S&P 500.

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **Gold, Nasdaq, S&P 500, EUR and GBP** (EUR and GBP as futures "because VWAP needs real volume"). **5-minute** base; **15-minute** variant. About 3 months of data. | spoken |
| 2 | Session & hours | VWAP is TradingView's **"VWAP session"** indicator (on screen, on "ES1! S&P 500 E-mini Futures · 5 · CME"); spoken, it "starts again every evening". The chart clock is labelled **UK**, so example times are UK time. **GAP: the reset time itself is not stated.** It is TradingView's session anchor, which is not spelled out in the video. One 15-minute example was "stopped out overnight", so trades evidently run past the session. An end-of-session exit is not stated. | spoken |
| 3 | Entry | **Long:** EMA9 crosses **above** VWAP **and** EMA9 > EMA21. **Short:** EMA9 crosses **below** VWAP **and** EMA9 < EMA21. **Enter at the next candle's open.** | spoken |
| 4 | Profit exit | **Target = 2R.** | spoken |
| 5 | Stop | **1.5 "average candles"** from entry. **GAP: how "average candle" is computed (lookback) is not stated.** If the stop and target are hit in the same candle, it counts as a loss. | spoken |
| 6 | Position sizing | **Risk £100 per trade.** | spoken |
| 7 | Positions at once | **GAP: not stated.** | — |
| 8 | Filters | None in the base rule. The VWAP-slope filter, London-open-only and NY-afternoon-only versions were tested as variants and failed on the hidden weeks. | spoken |
| 9 | Data | 5- and 15-minute OHLC **with volume** (for VWAP). A "real cost" is charged (about 1.5 pips on the FX futures). | spoken |

**Lookahead check:** the signal fires on candle close and the entry is the next open. No lookahead. The rules were "locked before we saw a single result", and the last weeks were held out.

**Claims.**
- Quote: "1,152 trades, risking £100 each time, you'd be down £20,400."
- Other claims:
  - About −£3,000 before costs.
  - 15-minute: 576 trades, −£780. S&P 15-minute: +£2,080.
  - Stop placed beyond the last 5 candles on 15-minute: +£960 in-sample and +£370 on the holdout.

**Evidence:** pre-set rules, costs, the same-candle-equals-loss convention, and a holdout. The sample is short (3 months), and the creator says so.

**Selling:** nothing seen.
