# TSLA VWAP band-2 reversion, mechanised Mind Math Money "method A" (Backtest Reality)

- **Type:** VWAP / deviation bands / mean reversion
- **Source:** "Mind Math Money VWAP Bands Strategy on TSLA | 60 Day Backtest (51 Trades)" by **Backtest Reality**, https://www.youtube.com/watch?v=ebUoPrH0f6Q (uploaded 2026-12-17)
- **Transcript:** the **only caption track is Hindi auto-captions** (the video is narrated in Hindi). **I translated the Hindi captions myself.** The English description contains the full rule list. Where a rule appears only in the description, it is marked.
- **Spec quality:** **NO**. Missing: position sizing (results are in % only). **On-screen frames** (00:40, 01:00, 01:20) show the rules as Hinglish slides. They confirm the stop at the candle's high or low and "max 2 trades/din" (per day), but show no sizing.
- This is a mechanised test of the Mind Math Money video (sRWvYmScLYQ), which this harvest rated too vague. The creator calls it "a mechanical version of his rules, not the same rules".

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **TSLA, 5-minute candles**, Yahoo Finance, 23 Sep – 16 Dec 2026 (60 days). | spoken (Hindi) |
| 2 | Session & hours | **New York time.** Entries **only after 10:30**. Any open trade is closed **at the session close**. | spoken: "after 10:30". Description: "New York" and the session-close exit. |
| 3 | Entry | Session VWAP from typical price, with **cumulative standard-deviation bands**. VWAP must be **flat**: it moved **less than 0.10% over the previous 30 minutes**. A 5-minute bar **trades at or beyond band 2 and closes back inside it**. **Enter at the next bar's open, toward VWAP.** | spoken: flat filter, band-2 touch and close back inside. Description: typical price, cumulative bands, next-bar-open entry. |
| 4 | Profit exit | **Target = VWAP.** Otherwise exit at the session close. | spoken and description |
| 5 | Stop | **The signal bar's high (shorts) or low (longs).** | description and screen ("stop candle ke high/low par") |
| 6 | Position sizing | **GAP: not stated.** | — |
| 7 | Positions at once | **Max 2 trades per day**, one instrument. | description and screen ("Max 2 trades/din") |
| 8 | Filters | The VWAP-flat filter; no entries before 10:30. | spoken |
| 9 | Data | TSLA 5-minute OHLC **with volume**. Spread and commission **not** included. | spoken |

**Lookahead check:**
- The flat filter uses the previous 30 minutes.
- The signal uses the closed bar, and the entry is the next open.
- The bands are cumulative within the session, so no future data is used.

**Claims.** In Hindi, so no direct English quote is possible. From the captions:
- 51 trades, 18 wins (35.3%).
- 15 exits at the VWAP target, 32 at the stop, 4 at session end.
- **+0.65% before costs**, max drawdown −2.88%; TSLA fell −4.72% over the same period.
- The creator's own verdict: "this is not an edge".

**Evidence:** a single 60-day test (the Yahoo 5-minute history limit) with no costs. The trade counts are shown.

**Selling:** nothing. The channel is new (4 views at harvest).
