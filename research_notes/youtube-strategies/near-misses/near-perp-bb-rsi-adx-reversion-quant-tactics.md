# NEAR perpetual: Bollinger reversion with RSI and ADX trend filters (Quant Tactics)

- **Type:** mean reversion (with a trend filter)
- **Source:** "Mean Reversion Trading Strategy Explained & Backtested – 179% Profit" by **Quant Tactics**, https://www.youtube.com/watch?v=c9-SIpy3dEw (uploaded 2025-08-08)
- **Transcript:** auto-captions (English), read in full. **On-screen frames** were checked at 05:30–06:45: the freqtrade hyperopt command, the best parameters, and the backtest UI.
- **Spec quality:** **NO**. The tuned parameters are now known from the screen. Still missing or ambiguous: the **stake (sizing) rule**, the **ATR period**, the **long stop formula**, and how the short RSI threshold relates to the tuned "55".

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **NEAR/USDT:USDT perpetual** (Binance futures config), **1h** trading timeframe with a **4h** informative timeframe. | screen |
| 2 | Session & hours | 24/7. Backtest **2024-06-01 to 2025-06-01**. Hyperopt timerange **2024-06-01 to 2025-02-01** (8 months), so only about Feb–Jun 2025 is out of sample. | screen |
| 3 | Entry | **Long:** 4h RSI > **55**; ADX(1h) > **20**; ADX(4h) > **25**; 1h close < lower Bollinger band (**period 15, 2 SD**, as tuned). **Short:** 4h RSI < **45** (spoken default); same ADX conditions; 1h close > upper band. Enter **on the next candle**. | spoken; tuned values from screen |
| 4 | Profit exit | **Long:** close above the upper band. **Short:** close below the lower band. ("Use Exit Signal: true") | spoken and screen |
| 5 | Stop | Hard stop **−20%** (stoploss = −0.2 on screen). ATR stop with **atr_mult 4.5**. **GAP: the long formula is ambiguous.** Spoken, it is "just below the low of the signal candle" and also "subtract 4.5 × ATR from the closing price". The short is "above the high of the signal candle plus 4.5 × ATR". The UI shows **"Custom Stoploss: false"**, so how the ATR stop was applied in the backtest is unclear. **GAP: ATR period not stated.** | spoken and screen |
| 6 | Position sizing | **GAP: not stated.** Starting balance 1,000 USDT, leverage 1, average stake 1,763.886 USDT (above starting balance, which suggests compounding, but the rule is not shown). | screen |
| 7 | Positions at once | **Max open trades = 1.** | screen |
| 8 | Filters | The RSI and ADX filters above. **GAP:** whether the tuned htf_rsi_threshold 55 also sets the short side (as 45 or otherwise) is not shown. | spoken and screen |
| 9 | Data | 1h and 4h OHLC (5-minute detail in the backtest). Isolated futures. | screen |

**Lookahead check:** signals on the closed candle, entry on the next candle. The 4h informative data must be completed candles only; freqtrade merges it that way by default, but the video does not say so.

**Claims.**
- Quote: "total profit of 179%". On screen: 179.351%.
- Other figures on screen:
  - 57 trades (19 long, 38 short), 77.19% winners, profit factor 2.567.
  - Max drawdown 19.318%; market change −66.768%.
- Most of the backtest overlaps the tuning window.

**Evidence:** real freqtrade output on screen. A short sample on one coin, mostly in-sample.

**Selling:** the strategy file on Patreon; a "pair-optimised version" is mentioned.
