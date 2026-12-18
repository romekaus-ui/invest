# NQ 5-minute opening range breakout with an ATR threshold and trend filter (SoloQuantTrader)

- **Type:** opening range breakout (volatility-scaled)
- **Source:** "This Simple NQ 5m ORB Strategy Backtested $85,440 Over 232 Trades" by **SoloQuantTrader**, https://www.youtube.com/watch?v=OI791yQSsps (uploaded 2026-09-25)
- **Transcript:** YouTube auto-captions (English), read in full; the description restates the rules. **On-screen frames** were checked at 02:33–03:00 and 04:30, covering TradeStation EasyLanguage code parts 1–3 and the report slide.
- **Spec quality:** **YES**: the video states all nine fields. There is one ambiguity, noted under Gaps.

## Spec

| # | Field | Rule | Where it comes from |
|---|---|---|---|
| 1 | Instrument & timeframe | **NQ** (E-mini Nasdaq-100 futures), **5-minute bars**, plus a daily bar for the filter. Test: Oct 2020 to about Aug 2026, 1,514 sessions. | spoken |
| 2 | Session & hours | **New York time.** The opening range is the single 09:30–09:35 bar. A signal bar must close **before 10:00** (the bar ending at 10:00 does not count). Exit at the open of the first bar after **16:00**. No overnight holding. | spoken and description |
| 3 | Entry (long only) | All three must be true: (1) a 5-minute bar **closes more than 1×ATR above the opening range high**, with ATR the **simple average** of true range over the last 14 five-minute bars (code input `ATRLength(14) { simple average of true range }`); (2) it is the **first such close today** and the bar closes before 10:00; (3) **yesterday's daily close is above its 20-day simple moving average**. Then **buy 1 contract at the next bar's open, at market.** | spoken |
| 4 | Profit exit | **No profit target and no trailing stop.** Sell at the **open of the first bar after 16:00 New York.** | spoken |
| 5 | Stop | **3×ATR below the fill**, placed right after entry. It is the only working order. | spoken |
| 6 | Position sizing | **1 contract.** Costs are $30 per round trip: $2.50 commission plus $12.50 slippage each way. | spoken |
| 7 | Positions at once | **One trade per day at most.** | spoken |
| 8 | Filters (when not to trade) | No trade if yesterday's daily close ≤ its 20-day SMA. No trade if the first close above the range high + 1 ATR comes at or after 10:00. No short side. | spoken |
| 9 | Data required | 5-minute and daily OHLC for NQ. Price only. | spoken |

## Lookahead check
- Signal on a bar's close, fill at the **next bar's open**. No lookahead.
- The trend filter uses **yesterday's** daily close and SMA. No lookahead.
- The ATR uses the 14 bars before the signal. No lookahead.
- "Only the first close like that today counts": if the first qualifying close comes after 10:00, there is no trade that day, even though a later bar might qualify. That is the creator's rule, kept as stated.

## Gaps (marked, not filled)
- Which bars feed the 14-bar ATR at 09:35–10:00 (regular session only, or including overnight bars) is still not explicit after reading the code frames. The code comment says the 5-minute buckets are "anchored at RTHOpen and running", which suggests regular-session bars, but no session setting was visible.
- How the futures roll is handled is not stated.

## Creator's claims
- Quote: "This five-minute opening range breakout made $85,440 on Nasdaq futures."
- Other claims:
  - 232 trades, 46.6% win rate, profit factor 1.56.
  - Average winner $2,200, average loser $1,227.
  - Max drawdown $14,470, bottoming 6 Aug 2026; the most recent stretch is the worst.
  - Every winner was held to the 16:00 exit.
  - The stop ranged from $165 to $4,695 per contract.

## Evidence
The video shows a coded backtest: TradeStation code on screen, an equity curve, and per-trade walk-throughs with exact prices. It is in-sample only; no out-of-sample split is mentioned. The creator flags the variable risk per trade and the recent drawdown.

## Selling
Nothing found in the video or the description excerpt that was read.
