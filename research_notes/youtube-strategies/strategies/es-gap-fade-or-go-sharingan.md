# ES gap: fade or gap-and-go, decided by the first 5-minute candle (The Sharingan Trader)

- **Type:** gap fill / gap continuation
- **Source:** "Overnight Sessions and Gaps on Real ES: Gap Fill vs Gap-and-Go and a Locked Backtest" by **The Sharingan Trader**, https://www.youtube.com/watch?v=pwQrXOUv9aI (uploaded 2026-11-10)
- **Transcript:** YouTube auto-captions (English, original), read in full. The description repeats the locked rule in writing.
- **Spec quality:** **YES**: the video states all nine fields. Two definitions are ambiguous and are noted under Gaps.
- **Creator's verdict:** "no edge after costs".

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | **ES** (E-mini S&P 500 futures), **5-minute** candles. Sample: September to November 2026, 47 sessions. | spoken and description |
| 2 | Session & hours | **Eastern Time.** Gap = prior regular-session close (16:00) to regular-session open (09:30). The signal is the **09:30–09:35 candle**. Entry at the **09:35 open**. **Flat by 15:55 ET.** | spoken and description |
| 3 | Entry | Trade only if the gap is at least 0.10× the 14-session average daily range. Read the close of the 09:30 candle. If it **closes against the gap** (back toward the prior close), **fade**: enter in the fill direction at the **next open (09:35)**. If it **closes with the gap**, **go**: enter in the gap direction at the next open. | spoken (07:04) and description |
| 4 | Profit exit | **Fade:** target = **prior regular-session close** (the gap fill). **Go:** target = **2R**. Otherwise flat at 15:55. | spoken and description |
| 5 | Stop | **Fade:** **1 tick beyond the first candle's extreme** (for a gap-down fade long, 1 tick below its low). **Go:** **1 tick beyond the first candle's other end** (for a gap-up go long, 1 tick below its low). | spoken |
| 6 | Position sizing | "Size from the stop." Results are in **R** (1R risk per trade). Minimum risk is 2 points. | spoken. The 2-point minimum appears in the description only. |
| 7 | Positions at once | **One trade per day.** | spoken |
| 8 | Filters (when not to trade) | Skip gaps smaller than 0.10× the 14-session average daily range ("That is noise, not a gap"). Five warm-up sessions are needed before the 14-session average exists. | spoken and description |
| 9 | Data required | ES 5-minute OHLC, with the regular-session close and daily ranges for 14 sessions. Price only. Overnight high and low are marked in the video, but the locked rule does not use them. | spoken |

## Lookahead check
- The gap and its size are known at 09:30, from the prior close, the open, and 14 completed sessions. No lookahead.
- The signal uses the close of the 09:30 candle, and the entry is at the next open (09:35). No lookahead.
- The rule was written at 09:16 ET on 2026-11-10, before any P&L was computed. That is a pre-commitment, but the sample is the same data the creator had been studying (in-sample).

## Gaps (marked, not filled)
- **Average daily range:** whether it uses regular-session or full Globex high minus low is not stated.
- **Minimum 2 points of risk:** whether a smaller-risk setup is skipped or the stop is widened to 2 points is not stated.
- **Contract roll:** not stated.

## Creator's claims
- Quote: "35 trades, 13 wins, and 22 losses for plus 2.05 R" (profit factor 1.1, before costs).
- Other claims:
  - With costs: −0.32R at 0.5 point per trade, and −2.69R at 1 point.
  - Gap-and-go only: +8.03R over 21 trades. Fades only: −5.99R over 14 trades.
  - Partial gaps: +6.85R. Full gaps: −4.8R.
  - Only 14 of 37 gaps of at least 0.1× the average range filled the same session.

## Evidence
The video shows real ES charts with exact prices for each worked trade and a locked rule with a timestamp. The sample is very small (35 trades over about 2 months) and in-sample, and the creator says so.

## Selling
Nothing seen.
