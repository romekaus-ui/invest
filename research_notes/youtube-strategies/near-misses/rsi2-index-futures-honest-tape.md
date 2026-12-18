# RSI(2) pullback on US index futures (Honest Tape)

- **Type:** mean reversion / short-term oscillator (Connors RSI(2))
- **Source:** "I Tested Larry Connors' RSI(2) Over 14 Years (70% Win Rate)" by **Honest Tape**, https://www.youtube.com/watch?v=XjTAti2RsJU (uploaded 2026-12-15)
- **Transcript:** **manual** English captions, read in full. The methodology repo is linked in the description. **On-screen frames** were checked at 00:40, 01:10 and 01:55. The rules slide confirms the spoken rules; there is no sizing or time zone on screen.
- **Spec quality:** **NO**. Missing: position sizing, the time zone of "15:59", and whether contracts may be held at the same time.
- **Creator's verdict:** "KO". The rule failed the pre-registered t > 2 test against a random uptrend hold.

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **NQ, ES, YM, RTY** futures (RTY from mid-2017). Daily signal, 1-minute execution. Development data 2011–2024; 2025 onward is a locked holdout. | spoken |
| 2 | Session & hours | Signal checked at the **15:59 close**; execution at the **16:00 1-minute bar open**. **GAP: time zone not stated.** | spoken |
| 3 | Entry | Long when the **close is above the 200-day moving average and RSI(2) < 10**. Indicators are built on a chained (roll-adjusted) return series. | spoken |
| 4 | Profit exit | Exit when the **close is above the 5-day moving average**. Positions are force-closed just before each contract roll. | spoken |
| 5 | Stop | **None.** "with no stop loss". | spoken |
| 6 | Position sizing | **GAP.** Results are given in basis points per trade; no contract count or risk amount is stated. Costs: $2.25 commission per side plus 1 tick of slippage per side. | spoken |
| 7 | Positions at once | **GAP.** The test is per contract; whether NQ, ES, YM and RTY positions can be open together in one account is not stated. | — |
| 8 | Filters | Only the 200-day MA filter. A short side (RSI(2) > 90 below the 200-day MA) was tested separately. | spoken |
| 9 | Data | Daily and 1-minute futures prices, roll-adjusted. | spoken |

**Lookahead check:** the signal is read at 15:59 and executed at 16:00, so there is no lookahead. The creator designed it this way on purpose.

**Claims.**
- Quote: "A 70% win rate across 411 trades."
- Other claims:
  - +24.6 basis points per trade net, with a 95% confidence interval of +6.8 to +41.4.
  - Against a random uptrend hold, the signal's excess is 11.9 basis points with t = 1.31, below the pre-registered t > 2, so the verdict is KO.
  - By contract: RTY −14.0 basis points per trade; NQ +35.7.

**Evidence:** pre-registered gates, a locked holdout, bootstrap tests, cost sensitivity, and a random-entry control. The methodology repo is public.

**Selling:** nothing. The description says they never DM viewers or take money to trade for them.
