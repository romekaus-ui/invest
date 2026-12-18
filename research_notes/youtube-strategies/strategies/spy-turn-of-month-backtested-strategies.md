# SPY turn-of-the-month (Backtested Strategies)

- **Type:** seasonality / calendar
- **Source:** "Turn of the Month Effect | Backtest Video | S&P 500 (SPY)" by **Backtested Strategies**, https://www.youtube.com/watch?v=BJbnLM1YXTU (uploaded 2026-01-27)
- **Transcript:** YouTube auto-captions (English), read in full
- **Spec quality:** **YES**: the video states all nine fields
- **Creator's verdict:** smoother than buy-and-hold, with the same Sharpe, and much lower growth.

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | **SPY**, **daily bars**, adjusted for splits and dividends. Test 1995–2024. | spoken |
| 2 | Session & hours | Trades execute **at the close**. | spoken. (The SPY close is 16:00 ET. That is an exchange fact, not something the video says.) |
| 3 | Entry | **Buy at the close of the last trading day of each month.** | spoken |
| 4 | Profit exit | **Sell the entire position at the close of the 3rd trading day of the new month.** | spoken |
| 5 | Stop | None. "That's it." The only exit is the calendar exit. | spoken |
| 6 | Position sizing | **100% of equity**, starting at $10,000. Costs are 1 basis point per side. Cash earns 0%. | spoken |
| 7 | Positions at once | One (a single SPY position, or cash). | spoken |
| 8 | Filters (when not to trade) | None. | spoken ("no moving averages or indicators") |
| 9 | Data required | Daily adjusted SPY closes and a trading calendar. | spoken |

## Lookahead check
- Whether today is the last trading day of the month is known from the exchange calendar in advance. No lookahead, provided the calendar is a schedule and not inferred from later data.
- Trading at the signal day's close requires a market-on-close order. The video assumes close fills.

## Gaps (marked, not filled)
- None among the nine fields.
- The data provider is unnamed ("a professional data provider").

## Creator's claims
- Quote: "the compound annual growth rate is 4.2%" (buy-and-hold: 10.8%).
- Other claims:
  - Max drawdown −22.3%, against −55.2% for buy-and-hold.
  - Time in the market 19.1%, 12 trades per year, 61.1% win rate.
  - Sharpe 0.6 for both.
  - Ending capital $34,129 for the strategy, against $217,87… for buy-and-hold (the caption cuts off there).

## Evidence
The video shows a backtest scorecard on screen with assumptions spelled out (costs, cash yield, no taxes). It compares to buy-and-hold over the same period. It is in-sample over 30 years.

## Selling
A "tuned parameter pack" offered by email; the video mentions a tuned version.
