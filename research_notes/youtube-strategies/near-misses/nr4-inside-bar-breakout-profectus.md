# NR4 inside-bar breakout, Toby Crabel style (Profectus AI)

- **Type:** narrow range / volatility contraction breakout
- **Source:** "The NR4 Strategy of Toby Crabel No-Coded (Fully Backtested)" by **Profectus AI**, https://www.youtube.com/watch?v=XLl4BaM3t1o (uploaded 2026-04-26)
- **Transcript:** auto-captions (English, original), read in full. **On-screen frames** were checked at 04:05, 04:20, 04:40, 14:25 and 14:35: the MT5 tester inputs and the Profectus block editor.
- **Spec quality:** **NO**. The clock is now known: broker **Server Time**, shown on screen. Still open: the **session end conflicts** (spoken "until 11, mostly", on screen **22:58**), and whether long and short can be open at once. The instrument and settings are presented as an "example".

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **Example:** USDJPY, **H4** (MetaTrader 5). | spoken |
| 2 | Session & hours | The check runs once a day at **01:05**. The "Run in session" block uses **Which time = Server Time** (the broker's MT5 server clock). **Start 01:05. End: GAP, the sources conflict:** spoken "until 11, mostly"; the inputs on screen (Profectus panel and MT5 tester) say **Endtime 22:58**. Counters reset at the end of the day. | spoken and screen |
| 3 | Entry | Candle 1 (the last closed candle) is an **inside bar**: high below candle 2's high and low above candle 2's low. **And** its range is **smaller than each of candles 2, 3 and 4** (lookback 4). Then **buy when price crosses candle 1's high**; **sell when price crosses candle 1's low**. | spoken |
| 4 | Profit exit | **Take profit = 100% of the stop distance (1:1).** | spoken (default setting) |
| 5 | Stop | **0.1% of current price.** | spoken (default setting) |
| 6 | Position sizing | **1% risk per trade.** | spoken |
| 7 | Positions at once | At most **one buy and one sell per day**. The block tree on screen has independent buy and sell branches, gated only by daily counters; no block checks for an open opposite position. **GAP: whether the "Buy now"/"Sell now" blocks themselves prevent holding both is not shown.** | spoken and screen |
| 8 | Filters | A spread filter: 100 in the MT5 tester (effectively off, as spoken); the Profectus inputs panel shows 10. Trade only inside the session window. | spoken and screen |
| 9 | Data | Price (OHLC and live bid/ask) and spread. | spoken |

**Lookahead check:** the pattern uses closed candles only, and entry is on a later price cross. No lookahead.

**Claims.**
- Quote: "this strategy is still profitable today."
- The title says "Fully Backtested", but **no backtest statistics are shown**: only a 3-trade chart replay (2 wins, 1 loss).

**Evidence:** none beyond the replay. Talk only.

**Selling:** the Profectus AI no-code platform. The strategy template is a link in the description.
