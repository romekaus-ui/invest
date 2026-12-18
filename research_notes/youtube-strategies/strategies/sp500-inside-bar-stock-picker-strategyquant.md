# Inside-bar breakout, S&P 500 stocks, ranked by compression (StrategyQuant)

- **Type:** narrow range / inside bar breakout
- **Source:** "Inside Bar Trading Strategy Tutorial (No Code) | Price Action Breakout Backtest" by **StrategyQuant**, https://www.youtube.com/watch?v=3pXwDPbIie8 (uploaded 2026-03-23)
- **Transcript:** auto-captions (English, original), read in full. **On-screen frames** were checked at 02:20, 02:30, 02:45, 03:20, 04:00, 04:30, 05:00, 05:40 and 07:10. They show the StrategyQuant X settings dialogs, which filled the gaps the narration left.
- **Spec quality:** **YES**. All nine fields are given, between the narration and the settings shown on screen. Ambiguities are listed under Gaps.

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | **S&P 500 stocks** ("[[S&P 500]]" symbol list, Stockpicker engine), **D1 (daily)**. Data window **1970-02-01 to 2026-02-28/29** (the last digit is not legible in the low-resolution preview). | screen (02:30 onward) |
| 2 | Session & hours | Entry is **triggered "Before Bar Open"**: the stop order is in place before the session opens. Exit is **triggered "On Bar Close"**. | screen and spoken. US equity session times are exchange facts, not from the video. |
| 3 | Entry | Inside bar: **High[0] < High[1] and Low[0] > Low[1]**. Place a **buy stop at High[1]** (the mother bar's high), **valid for 1 bar**. | spoken and screen |
| 4 | Profit exit | **Close below the lowest low of the last 5 bars**, evaluated on bar close. There is no fixed target. | spoken |
| 5 | Stop | **Initial stop at Low[1]** (the mother bar's low). | spoken; "Stop Loss" enabled on screen |
| 6 | Position sizing | **"Fixed amount (Stockpicker)"**, with the field **"RiskedMoney" = 10,000**. Initial capital is 10,000. Fractional shares are off. | screen (02:30) |
| 7 | Positions at once | **Max open positions (long) = 5**; short = 0. | screen (05:40) |
| 8 | Filters | **Ranking** when more than 5 stocks signal: position score = **(High[1] − Low[1]) / (High[0] − Low[0])**, highest first. **Version 2:** trade only when the **close of a SPY daily sub-chart ("SPY.D") is above its 200-day EMA**. | screen (05:40, 07:10) and spoken |
| 9 | Data | Daily OHLC for the S&P 500 list and SPY. Commission "No commissions / no swap" and slippage 0 were shown at the default settings (02:20). | screen |

## Lookahead check
- The stop order uses completed bars only, so there is no lookahead.
- **Survivorship risk:** whether "[[S&P 500]]" is today's member list applied back to 1970, or point-in-time membership, is not shown. A current-members list would flatter the results.

## Gaps (marked, not filled)
- **"RiskedMoney" = 10,000 under "Fixed amount":** the label suggests $10,000 at risk, while "fixed amount" suggests a $10,000 position. Which one StrategyQuant applies is not explained in the video.
- **Costs** were seen only on the default settings screen, before the symbol was changed. Whether they stayed at 0 is not shown again.
- The filtered (version 2) run has no numbers on screen or in speech.

## Creator's claims
- Quote: "an annual return of approximately 10%" (unfiltered).
- The on-screen preview reads:
  - yearly average return **10.61%**, but **CAGR 3.52%**. The "10%" is a non-compounded average on a fixed $10k.
  - Sharpe 0.7, profit factor 1.36, 35.83% winners.
  - Open drawdown about −24%.
  - The trade count is illegible.

## Evidence
A real StrategyQuant backtest, with the settings shown. In-sample only; no out-of-sample test.

## Selling
StrategyQuant software. The video funnels to a free AI-lab licence.
