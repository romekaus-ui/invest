# H1 reversal candlestick patterns at a new 20-candle high or low (Dominic Walsh)

- **Type:** candlestick patterns
- **Source:** "Top & Bottom Candlestick Patterns: All 12 Tested on 28,877 Trades" by **Dominic Walsh – Learn To Trade** (forexobroker), https://www.youtube.com/watch?v=Lbs8Ge_Z8f4 (uploaded 2026-11-11)
- **Transcript:** YouTube auto-captions (English), read in full. The description gives the test settings in writing.
- **Spec quality:** **YES for 8 of the 12 patterns**: hammer, shooting star, hanging man, inverted hammer, bullish and bearish engulfing, and tweezer top and bottom. **NO for 4**: piercing line, dark cloud cover, morning star, evening star. Those need a "big" first candle, and the video never defines "big".
- **Creator's verdict:** after costs, the patterns did no better than a blind entry at the same place. Only the tweezer top passed the creator's pre-set bar, and only on one of the two price feeds.

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | **XAUUSD, EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD**, **1-hour** candles. 4-hour and daily were used as checks only. Feed 1: IC Markets demo history, Jan 2014 – Jun 2023 (GBPUSD, USDJPY and USDCAD from Jul 2021). Feed 2: Dukascopy, Jun 2023 – Oct 2026. | spoken and description |
| 2 | Session & hours | All hours. Every hourly candle qualifies, and there is no session filter. | spoken ("Every pattern at a new 20-candle high or low became a trade") |
| 3 | Entry | **Place:** a top pattern counts only if its high is the **highest of the last 20 candles**; a bottom pattern counts only if its low is the **lowest of the last 20**. **Enter at the next candle's open.** Bottoms are longs and tops are shorts. The pattern definitions are below. | spoken |
| 4 | Profit exit | **Target = 2R.** Time exit **after 200 candles** at the latest. | spoken. The 200-candle exit is in the description only. |
| 5 | Stop | **0.1 × ATR(14) beyond the pattern's extreme** (spoken as "a tenth of an average candle"). If one candle touches both the stop and the target, it **counts as the stop**. | spoken. ATR(14) is in the description. |
| 6 | Position sizing | Results are per $ of risk (R-normalised): each trade risks the same amount. | spoken ("cents per dollar risked") |
| 7 | Positions at once | **Unlimited.** Trades may overlap, across patterns and across markets. | description ("Trades overlap and markets are related") |
| 8 | Filters (when not to trade) | Only the 20-candle-extreme location rule. The "four rules traders add" were tested separately as variants and are not part of the base spec. | spoken |
| 9 | Data required | H1 OHLC and the broker spread. Commission and swap are **not** modelled. Price only. | description |

### Pattern definitions (as spoken)

| Pattern | Rule |
|---|---|
| Hammer (bottom) | Lower wick **≥ 2× body**. Upper wick **≤ ¼ of the candle's range**. Body colour doesn't matter. Must be at a new 20-candle low. |
| Shooting star (top) | A hammer flipped: upper wick ≥ 2× body, lower wick ≤ ¼ of range, at a new 20-candle high. |
| Hanging man (top) | Hammer shape at a new 20-candle **high**. |
| Inverted hammer (bottom) | Shooting-star shape at a new 20-candle **low**. |
| Bullish engulfing (bottom) | Red candle, then a green candle that **opens ≤ the red close and closes ≥ the red open**. Bodies only; wicks don't count. |
| Bearish engulfing (top) | The mirror of the bullish engulfing. |
| Tweezer bottom | Red candle, then green, with **lows within 1/20 of an average candle**. |
| Tweezer top | Green, then red, with highs within 1/20 of an average candle. |
| Piercing line / dark cloud | After a **"big"** red (green) candle, the next candle opens at or beyond its close and closes beyond the middle of its body, but not beyond its open. **"Big" is undefined, so these are not spec quality.** |
| Morning / evening star | A **"big"** candle, then a small one (body ≤ 30% of the first), then a candle closing beyond the middle of the first body. **"Big" is undefined, so these are not spec quality.** |

## Lookahead check
- The pattern is complete at the close of its last candle. Entry is at the next candle's open. No lookahead.
- The 20-candle extreme is measured up to and including the pattern candle. No lookahead.
- The same-candle stop-and-target case is resolved as a loss. That is conservative.

## Gaps (marked, not filled)
- **Tweezer tolerance:** "1/20 of an average candle" is spoken. The description defines "average candle" as ATR(14) only for the stop. Using ATR(14) for the tweezer tolerance as well is an **assumption**, not a stated rule.
- **"Big" first candle** for the piercing line, dark cloud cover and the stars: undefined.
- **Spread:** a fixed retail spread is charged, but its value per market is not stated.

## Creator's claims
- Quote: "only about three in ten marked the real turn. Seven in ten failed."
- Other claims:
  - 28,877 trades.
  - After costs, the patterns averaged −8 to −11 cents per $ risked, against −10 to −11 cents for the blind entry.
  - Only the tweezer top beat the blind entry on feed 1, and it did not on feed 2.

## Evidence
- Two independent data feeds.
- A blind-entry control, a winner rule fixed before the test, and month-block margins.
- Example trades were chosen deliberately as 6 that worked and 7 that failed.
- The creator says overlapping trades make the margins only "rough guides".

## Selling
Paid prop-firm Expert Advisors, MT4 and MT5 indicators, and TradingView tools (forexobroker.com). There is also a free cheat sheet.
