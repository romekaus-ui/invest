# ES overnight hold, close to open (QuantPad AI)

- **Type:** time of day / overnight drift
- **Source:** "How To Trade The Overnight Drift" by **QuantPad AI**, https://www.youtube.com/watch?v=-jTA5j8ikMs (uploaded 2026-11-11). This is a **56-second Short**; most of the detail is in the description.
- **Transcript:** auto-captions (English, original), read in full. The description was read too. **On-screen frames** were checked at 00:20, 00:40, 00:46 and 00:51.
- **Spec quality:** **NO**. Missing: the stop is never mentioned, and weekend, holiday and roll handling are not stated.

| # | Field | Rule | Source |
|---|---|---|---|
| 1 | Instrument & timeframe | **ES** (NQ also tested), **1-minute bars**, 2011–2026: 3,843 ES nights. | description |
| 2 | Session & hours | **New York time** (the charts on screen are labelled "A.M. ET"). Hold from the **15:59 close** to the **09:30 open**. | description and screen |
| 3 | Entry | **Buy 1 ES at the 15:59 close, every night.** | description ("every night") |
| 4 | Profit exit | **Sell at the 09:30 open.** | description |
| 5 | Stop | **GAP: not mentioned.** | — |
| 6 | Position sizing | **1 contract.** Cost $16.50 per round trip. | spoken and description |
| 7 | Positions at once | One. | description |
| 8 | Filters | None. **GAP:** whether Friday-to-Monday and holiday nights are included is not stated. | — |
| 9 | Data | ES 1-minute prices. **GAP: roll handling.** | description |

A second rule in the same video, buying 1 ES at 02:00 and selling at 03:00 NY every night, **lost $26,110 after costs** (+$37,300 before). The walk-forward hour-picking version lost $26,743. The creator says not to trade it.

**Lookahead check:** fixed clock times only. No lookahead.

**Claims.**
- Quote: "One contract made 152,000 after costs." The description gives $152,341.
- The card on screen reads "S&P · one contract every night · +$152,341 after costs".
- The video cites the NY Fed staff report "The Overnight Drift" (2020).

**Evidence:** summary cards only: a by-window bar chart, a by-year bar chart, and a night-by-night heat strip. There is no trade list. The channel appears to be AI-narrated.

**Selling:** **QuantPad**, the channel's own data platform. The end card reads "QuantPad · Every CME futures trade since 2010 + US stocks, options and order-book depth… link in the description". The auto-caption "QuantConnect" was a mishearing of QuantPad.
