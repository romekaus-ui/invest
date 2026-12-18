# 15-minute opening range breakout, Nasdaq 100 (Tradecheck)

- **Type:** opening range breakout
- **Source:** "Opening Range Breakout Strategy – 188 Days Backtest" by **Tradecheck**, https://www.youtube.com/watch?v=2O6SqFkUIEk (uploaded 2026-11-29)
- **Transcript:** YouTube auto-captions (English, original), read in full
- **Spec quality:** **YES**: the video states all nine fields
- **Creator's verdict:** the strategy as stated **loses money** (−7.8R over 187 trades). The spec is here because it is complete, not because it works.

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | Nasdaq 100 **index** (NDX) on TradingView, 15-minute candles, regular session only. Test window: 2 Mar – 25 Nov 2026 (188 trading days). | spoken |
| 2 | Session & hours | New York session. The opening range is the 09:30–09:45 New York candle. The trade closes "at the end of the day" if neither the stop nor the target is hit. | spoken. (The regular session closes at 16:00 ET. That is an exchange fact, not something the video says.) |
| 3 | Entry | Wait for a 15-minute candle to **close** outside the opening range. A close above the range high means **long at that candle's close**; a close below the range low means **short at that candle's close**. "A wick alone doesn't count." | spoken |
| 4 | Profit exit | A target of **2R**, where R = the distance from entry to stop. Otherwise **close at the end of the day**. | spoken |
| 5 | Stop | The **other side of the range**: the range low for longs, the range high for shorts. | spoken |
| 6 | Position sizing | Results are measured in **R**: every trade risks 1R. The video gives no money amount. | spoken |
| 7 | Positions at once | **One trade per day at most.** "No exceptions, no discretion." | spoken |
| 8 | Filters (when not to trade) | No filter in the base rule. Day-type filters were tested only as variants (see claims). | spoken |
| 9 | Data required | 15-minute OHLC for NDX, regular session. Price only. | spoken |

Fill convention: if the stop and the target are both hit inside the same candle, the trade **counts as a loss**. Results are before commissions and slippage; costs are added separately.

## Lookahead check
- The entry is at the close of the candle that produced the signal, and that close is known at that moment. No lookahead.
- The opening range is complete at 09:45, before any signal can occur. No lookahead.
- The same-candle stop-and-target case is settled pessimistically, so intrabar ordering cannot inflate results.
- Not tradable as stated: the cash index itself cannot be traded. An implementation would need a proxy (NQ/MNQ futures, QQQ, or a CFD), and the video does not name one.

## Gaps (marked, not filled)
- Which tradable instrument to use (see above).
- The exact end-of-day exit time (the video says only "end of the day").

## Creator's claims
- Quote: "the win rate was 43% and the total result was minus 7.8 R" (over 187 trades).
- Other claims:
  - About 9% of trades reached 2R, 39% hit the stop, and more than half closed at end of day.
  - Max drawdown was over 15R. With 2 points of cost per trade the total was about −10R.
  - A 60-minute range with a 1R target made +9.7R, but split into halves it was +10.7R then −1R.
  - 36 versions were tested in total. The creator warns this is how overfitting happens.

## Evidence
The video shows a full-sample backtest with an equity curve and statistics on screen, and walks through individual trades. The test window is short (188 days). The creator does an in-sample/out-of-sample split for the variant and reports the failure openly.

## Selling
Nothing seen in the video.
