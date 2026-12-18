# YouTube strategy harvest: testable rules only

Harvested 2026-12-18 with `/watch` (local engine, captions, no speech-to-text fallback), plus on-screen frames for 17 videos. **No trading, no broker connection, no orders.** These are research notes. Nothing here is a recommendation.

**Scope:** 68 videos across 13 listed types and 4 added types (short-term oscillator pullback / RSI(2), narrow range / inside bar, pairs / statistical arbitrage, overnight session).
- **67 read in full.** 1 could not be retrieved.
- **7 strategies reached spec quality.** All nine required fields are stated in the video, its own description, or on screen. Two of the seven (#62 and #63) were promoted after on-screen frames were read; see "On-screen frames" below.
- **9 near misses.** Entry and exit can be coded, but at least one required field is missing. They have partial specs with each gap marked.
- **51 too vague.**

## Files

- [strategies/](strategies/): spec-quality strategies, one file each
- [near-misses/](near-misses/): partial specs, **not** spec quality; each gap is marked "GAP"

Every file has these sections:
- the nine fields, each with where it came from (spoken, description, screen, or exchange fact labelled "not from video")
- a lookahead check
- the gaps
- the creator's claims, quoted
- what evidence was shown
- what the creator sells

## Summary table

Spec quality: **YES** means all nine fields are stated. **Near miss** means codeable but a field is missing (see near-misses/). **No** means too vague. **—** means not retrieved.

| # | Strategy | Type | Timeframe | Source | Spec quality |
|---|---|---|---|---|---|
| 1 | Bollinger(100) 3-SD breakout; "20% flipper" | trend following | daily | Critical Trading [FdU3q1wspbk](https://youtu.be/FdU3q1wspbk) | Near miss *(after frames)* |
| 2 | EURJPY 200-EMA pullback, swing-high break | trend following | 30m | Trading Rush [TkqqeCB-CZE](https://youtu.be/TkqqeCB-CZE) | No |
| 3 | Trend definitions via SMAs/MACD | trend following | daily | ChartMill [zHaGZK5FCfw](https://youtu.be/zHaGZK5FCfw) | No |
| 4 | Moving-average trend template | trend following | n/s | ENTRIQ [HLmyal9uhRU](https://youtu.be/HLmyal9uhRU) | No |
| 5 | NEAR perp BB + RSI + ADX reversion | mean reversion | 1h / 4h | Quant Tactics [c9-SIpy3dEw](https://youtu.be/c9-SIpy3dEw) | Near miss *(after frames)* |
| 6 | SPY 5-bar z-score (4,360 tests) | mean reversion | daily | Algovibes [7G8HOUttqIw](https://youtu.be/7G8HOUttqIw) | No |
| 7 | Keltner/BB excursion + 2B failure | mean reversion | n/s | NetPicks [eK2yatANcNU](https://youtu.be/eK2yatANcNU) | No |
| 8 | "Right side of the V" | mean reversion | intraday | Lance Breitstein [wtQIj6Apiq0](https://youtu.be/wtQIj6Apiq0) | No |
| 9 | SPY RSI(2) | RSI(2) pullback *(added)* | daily | BacktestedHub [f-WJMtSPevs](https://youtu.be/f-WJMtSPevs) | No |
| 10 | RSI(2) on NQ/ES/YM/RTY | RSI(2) pullback *(added)* | daily signal, 1m fill | Honest Tape [XjTAti2RsJU](https://youtu.be/XjTAti2RsJU) | Near miss |
| 11 | Six Connors SPY variants | RSI(2) pullback *(added)* | daily | Quantified Strategies [gX8FjjKR7ec](https://youtu.be/gX8FjjKR7ec) | No |
| 12 | Level break, retest and fail | failed breakout | M15 / M1 | DPMTrading [ISQPkGNPR7s](https://youtu.be/ISQPkGNPR7s) | No |
| 13 | Daily bull-trap short at 20-day ceiling | failed breakout | daily | The Bid Ask [80482rueADw](https://youtu.be/80482rueADw) | No |
| 14 | "Most breakouts fail" signal day | failed breakout | daily + intraday | Stacey Burke [z1CfgVgxlXA](https://youtu.be/z1CfgVgxlXA) | No |
| 15 | 5-min ORB break and retest | breakout | 5m | Scarface Trades [fELzjrW-Ga8](https://youtu.be/fELzjrW-Ga8) | No |
| 16 | **15-min ORB, Nasdaq 100** | opening range | 15m | Tradecheck [2O6SqFkUIEk](https://youtu.be/2O6SqFkUIEk) | **YES**: [spec](strategies/orb-15m-nasdaq100-tradecheck.md) |
| 17 | ORB as entry on pre-formed setups | opening range | 5m / 30m | Freedom Trades [8jmPrIO-8_4](https://youtu.be/8jmPrIO-8_4) | No |
| 18 | SPX 15-min ORB, plus pullback variant | opening range | 15m / 5m | Trading Steady [ZF8uKPqAu8M](https://youtu.be/ZF8uKPqAu8M) | No |
| 19 | ORB on "in-play" stocks | opening range | ~30m | Lance Breitstein [QmPUp9ISuDw](https://youtu.be/QmPUp9ISuDw) | No |
| 20 | **NQ 5-min ORB + 1 ATR + 20-day SMA filter** | opening range | 5m | SoloQuantTrader [OI791yQSsps](https://youtu.be/OI791yQSsps) | **YES**: [spec](strategies/orb-5m-atr-nq-soloquanttrader.md) |
| 21 | VWAP SD bands 68/95/99 | VWAP | intraday | Mind Math Money [sRWvYmScLYQ](https://youtu.be/sRWvYmScLYQ) | No |
| 22 | VWAP as confluence | VWAP | intraday | Tom Crown [SeqVUNanFeY](https://youtu.be/SeqVUNanFeY) | No |
| 23 | VWAP and market-profile caution | VWAP | intraday | Tom Vorwald [VumVuGnCcFM](https://youtu.be/VumVuGnCcFM) | No |
| 24 | VWAP SD "rhythms" | VWAP | intraday | Unstash / PEPRO [UpiSAySPDb4](https://youtu.be/UpiSAySPDb4) | No |
| 25 | 9 EMA / VWAP cross + 21 EMA | VWAP | 5m / 15m | The Trading Foundry [VdTsnT7RK9g](https://youtu.be/VdTsnT7RK9g) | Near miss |
| 26 | TSLA VWAP band-2 reversion | VWAP deviation | 5m | Backtest Reality [ebUoPrH0f6Q](https://youtu.be/ebUoPrH0f6Q) | Near miss |
| 27 | VWAP + 50 EMA rejection | VWAP | 3m / 15m | Code4Traders [jDmbTFBq1m8](https://youtu.be/jDmbTFBq1m8) | No |
| 28 | Footprint zeros as targets | order flow | intraday | Orderflowtalks [riDjExaD9A0](https://youtu.be/riDjExaD9A0) | No |
| 29 | Absorption initiation pattern | order flow | 4h example | TradingLab [ljk9BovCSqI](https://youtu.be/ljk9BovCSqI) | No |
| 30 | ES footprint delta trap + exhaustion | order flow | 1m | Futures Flow [Gi4qyX5Aszo](https://youtu.be/Gi4qyX5Aszo) | No |
| 31 | Effort vs result at value levels | order flow / depth | intraday | Jesse Rogers (Casper) [kaAGGG0b8eg](https://youtu.be/kaAGGG0b8eg) | No |
| 32 | Gap-fill-by-time statistics | gap fill | intraday | edgeful [xVwUGqZVV08](https://youtu.be/xVwUGqZVV08) | No |
| 33 | SPY small-gap fade to 10:30 | gap fill | 5m | KNOWN ISSUE [S08cufT-FgQ](https://youtu.be/S08cufT-FgQ) | Near miss |
| 34 | Gap into daily S/R zone | gap fill | daily + intraday | Wysetrade [qkChxbuUqvU](https://youtu.be/qkChxbuUqvU) | No |
| 35 | **ES gap fade-or-go by first 5-min candle** | gap fill / gap-and-go | 5m | The Sharingan Trader [pwQrXOUv9aI](https://youtu.be/pwQrXOUv9aI) | **YES**: [spec](strategies/es-gap-fade-or-go-sharingan.md) |
| 36 | XAUUSD prior-day high/low stop orders | S/R, daily H/L | M1 test, daily levels | Trading Steady [aHbP0lXLZOs](https://youtu.be/aHbP0lXLZOs) | No |
| 37 | PDH/PDL sweep or break-retest + FVG | S/R, daily H/L | intraday | Tom Crown [eA4rPFoGtmc](https://youtu.be/eA4rPFoGtmc) | No |
| 38 | PDH/PDL hit statistics | S/R, daily H/L | intraday | Day Trading & Jesus [TsLu_HUl-To](https://youtu.be/TsLu_HUl-To) | No |
| 39 | PDH/PDL sweep vs acceptance | S/R, daily H/L | 5m | Chart Champions [mgK6kHH3RJI](https://youtu.be/mgK6kHH3RJI) | No |
| 40 | 9/20 EMA cross at S/R zone | MA crossover | 5m | Trading Data [X62sKUpgZaQ](https://youtu.be/X62sKUpgZaQ) | No |
| 41 | EURUSD SMA 15/25/50 cross EA | MA crossover | daily | Trading Strategy Testing [Ey5MWff108s](https://youtu.be/Ey5MWff108s) | No |
| 42 | Four always-long crossovers | MA crossover | daily / 1h | TrendSpider [lTn3pcQ3Soo](https://youtu.be/lTn3pcQ3Soo) | No |
| 43 | 9/20 EMA cross + optional RSI | MA crossover | intraday FX | HowToTrade [6dpiGLN4Ovc](https://youtu.be/6dpiGLN4Ovc) | No |
| 44 | 100-day high; BTC 25-day high; 4-ETF rotation | momentum | daily / monthly | Quantified Strategies [6NWcKpupjJo](https://youtu.be/6NWcKpupjJo) | No |
| 45 | Indian sector-ETF momentum score, top 2 | momentum | monthly | Quantinuous [WjaPSFGesQg](https://youtu.be/WjaPSFGesQg) | No |
| 46 | Nifty 200 top-10 momentum, one-shot | momentum | daily | Quantinuous [Gm35mWba1BI](https://youtu.be/Gm35mWba1BI) | No |
| 47 | XAUUSD SMA alignment + RSI pullback | momentum | daily | TraderNick [-9A8qZpEPac](https://youtu.be/-9A8qZpEPac) | No |
| 48 | "ATR bands" (rules paywalled) | volatility | daily | Quantified Strategies [LXVwz2KE6O8](https://youtu.be/LXVwz2KE6O8) | No |
| 49 | VIX/ATR/BB explainer | volatility | — | Quantified Strategies [UZDotPB03bc](https://youtu.be/UZDotPB03bc) | No |
| 50 | 15-min ORB + ATR range filter | volatility (+ ORB) | 15m | Trading Steady [1Lq9OUAdGKs](https://youtu.be/1Lq9OUAdGKs) | No |
| 51 | Low-ATR breakout, Heikin Ashi direction | volatility | 30m | Data Trader [Qy_5SVuHmYI](https://youtu.be/Qy_5SVuHmYI) | No (also lookahead) |
| 52 | **SPY turn-of-the-month** | seasonality | daily | Backtested Strategies [BJbnLM1YXTU](https://youtu.be/BJbnLM1YXTU) | **YES**: [spec](strategies/spy-turn-of-month-backtested-strategies.md) |
| 53 | S&P 500 turn-of-month ("ultimo") | seasonality | daily | Quantified Strategies [H7asjNMQ0OU](https://youtu.be/H7asjNMQ0OU) | No |
| 54 | Five calendar trades (Santa, Russell, Easter…) | seasonality | daily | Quantified Strategies [AX8g8iy1CJE](https://youtu.be/AX8g8iy1CJE) | No |
| 55 | SPY turn-of-month, 4th-to-last day | seasonality | daily | BacktestedHub [-7_2kGm5moE](https://youtu.be/-7_2kGm5moE) | No |
| 56 | **12 reversal candles at 20-bar extremes** | candlestick patterns | 1h | Dominic Walsh [Lbs8Ge_Z8f4](https://youtu.be/Lbs8Ge_Z8f4) | **YES for 8 of 12 patterns**: [spec](strategies/h1-reversal-candles-at-20-bar-extremes-dominic-walsh.md) |
| 57 | "First Candle Rule" FVG | candlestick / ORB | 15m + 5m | Jesse Rogers (Casper) [Qxlu8v_6G3Y](https://youtu.be/Qxlu8v_6G3Y) | No |
| 58 | "One box" scalper | candlestick / ORB | 1m | Scarface Trades [FEmD-hK1-yU](https://youtu.be/FEmD-hK1-yU) | No |
| 59 | 4H engulfing ("90% win rate?") | candlestick patterns | 4h | AForex [efLb5AgFSpM](https://youtu.be/efLb5AgFSpM) | — not retrieved |
| 60 | Crabel NR7 | narrow range *(added)* | daily | StatOasis [r8tnISF3y-s](https://youtu.be/r8tnISF3y-s) | No |
| 61 | NR4 inside-bar breakout | narrow range *(added)* | H4 (example) | Profectus AI [XLl4BaM3t1o](https://youtu.be/XLl4BaM3t1o) | Near miss |
| 62 | **S&P 500 inside-bar stock picker** | narrow range *(added)* | daily | StrategyQuant [3pXwDPbIie8](https://youtu.be/3pXwDPbIie8) | **YES** *(after frames)*: [spec](strategies/sp500-inside-bar-stock-picker-strategyquant.md) |
| 63 | **KO/PEP z-score pairs** | pairs *(added)* | daily | Hard Numbers [h22vkvEll1A](https://youtu.be/h22vkvEll1A) | **YES** *(after frames)*: [spec](strategies/ko-pep-zscore-pairs-hard-numbers.md) |
| 64 | BTC/ETH ratio bands | pairs *(added)* | daily | Algovibes [YB45lDG3FTc](https://youtu.be/YB45lDG3FTc) | Near miss |
| 65 | GBPUSD/EURUSD cointegration z-score | pairs *(added)* | daily | Crypto Wizards [cNsH6ZFNuUg](https://youtu.be/cNsH6ZFNuUg) | No |
| 66 | "Midnight Madness" overnight reversal | overnight *(added)* | 1h | The Rumers [MA9VZz5KDI8](https://youtu.be/MA9VZz5KDI8) | No |
| 67 | ES overnight hold, close to open | overnight / time of day *(added)* | 1m data, overnight hold | QuantPad AI [-jTA5j8ikMs](https://youtu.be/-jTA5j8ikMs) | Near miss |
| 68 | Premarket high/low "power bar" | overnight / open *(added)* | n/s | Trade Your Edge [azoKoV61lMU](https://youtu.be/azoKoV61lMU) | No |

n/s = not stated in the video.

## Too vague: one line each

Near misses (partial specs in [near-misses/](near-misses/)):
- **#1 Critical Trading.** The slides give the stop (20-day ATR × 2), 10 positions and the index filters; position size per stock and fill timing are still not shown.
- **#5 Quant Tactics.** The tuned parameters are on screen; the stake rule, the ATR period and the long stop formula are still not defined.
- **#10 Honest Tape RSI(2) futures.** Position sizing and the time zone of "15:59" are not stated; whether contracts can be held together is not stated.
- **#25 Trading Foundry 9 EMA/VWAP.** The "average candle" lookback and concurrent positions are not stated. The VWAP is TradingView's "VWAP session" and the chart clock is UK (on screen), but the reset time is not stated.
- **#26 Backtest Reality TSLA VWAP bands.** Position sizing is not stated.
- **#33 KNOWN ISSUE SPY gap fade.** The fill price on the 2nd bar (open or close) and sizing are not stated.
- **#61 Profectus NR4.** The clock is broker server time (on screen), but the session end conflicts: spoken 11:00, 22:58 on screen. Instrument and settings are an "example".
- **#64 Algovibes BTC/ETH.** The daily close time and time zone are not stated; fills at the same value that made the signal.
- **#67 QuantPad overnight hold.** ET is confirmed on screen; the stop is never mentioned; weekends, holidays and roll are not stated.

Others:
- **#2 Trading Rush.** "Swing high" and "pullback" are undefined; no hours or sizing.
- **#3 ChartMill.** An educational overview with no exits or stops.
- **#4 ENTRIQ.** The creator says the numbers are samples, not recommendations.
- **#6 Algovibes SPY z-score.** No exit rule; zero significant results after multiple-testing correction.
- **#7 NetPicks.** No profit exit; the "2B" and reversal candle are undefined.
- **#8 Lance Breitstein (V).** Discretionary "turn"; no target.
- **#9 BacktestedHub RSI(2).** Thresholds "10 or even five" and an ambiguous exit; its own claims contradict each other.
- **#11 Quantified Strategies Connors.** No stop, sizing or execution timing; variant 6 has no exit.
- **#12 DPMTrading.** Levels and bias are subjective.
- **#13 The Bid Ask bull trap.** The "test" tolerance and the "just above" stop offset are undefined (the on-screen example counts a high $0.05 below the ceiling as a test); no sizing.
- **#14 Stacey Burke.** No entry trigger or stop.
- **#15 Scarface ORB retest.** Retest-candle quality and the "choppy day" filter are discretionary.
- **#17 Freedom Trades.** The setup and exit are discretionary.
- **#18 Trading Steady ORB.** The ATR range-filter thresholds and sizing are not stated.
- **#19 Lance Breitstein ORB.** No stop or target; "in-play" is discretionary.
- **#21 Mind Math Money.** "Flat" and "sloping" are undefined; no stops or targets. A mechanised test is #26.
- **#22 Tom Crown VWAP.** Confluence-based; the stop and target are not exact.
- **#23 Tom Vorwald.** Concepts only.
- **#24 Unstash/PEPRO.** No stop; rhythm classification is discretionary.
- **#27 Code4Traders.** "Rejects" is undefined; no session hours; manual replay.
- **#28 Orderflowtalks.** Targets only; no entry or stop.
- **#29 TradingLab.** Zone and target are discretionary; one example.
- **#30 Futures Flow.** The delta-trap threshold and how confluences combine are not stated. This is the closest order-flow spec found.
- **#31 Jesse Rogers order flow.** No thresholds; the English captions appear machine-translated.
- **#32 edgeful.** A statistic, not a strategy.
- **#34 Wysetrade.** The confirmation step is in paid guides.
- **#36 Trading Steady PDH/PDL.** The order-cancel cutoff time and day boundary are not stated (the chart is OANDA XAUUSD at UTC-4).
- **#37 Tom Crown PDH/PDL.** Discretionary FVG and momentum.
- **#38 Day Trading & Jesus.** Statistics only, without the data shown.
- **#39 Chart Champions.** "Quickly", the timeframe and the target menu are not fixed.
- **#40 Trading Data.** Zone drawing is discretionary.
- **#41 TST SMA cross.** The entry fill, the day boundary and max positions are not stated (the test window 2018-08-01 to 2021-08-01 is on screen).
- **#42 TrendSpider.** No stops, sizing or costs; tickers shown only as winners.
- **#43 HowToTrade.** Several optional rules ("whatever you want to do").
- **#44 Quantified Strategies momentum.** No stops or sizing; the BTC exit is ambiguous.
- **#45 Quantinuous ETF momentum.** Only 4 of the 10 ETFs are named on screen (BANKBEES, ITBEES, PHARMABEES, GOLDBEES); the return definition is not given.
- **#46 Quantinuous Nifty 200.** Selection comes from a proprietary screener; a one-shot test.
- **#47 TraderNick.** Discretionary structure stops; sponsored.
- **#48 Quantified Strategies ATR bands.** The rules are paywalled.
- **#49 Quantified Strategies explainer.** No strategy.
- **#50 Trading Steady ORB + ATR.** The instrument is OANDA SPX500 on 15m at UTC-4 (on screen); still no sizing or cutoff time.
- **#51 Data Trader.** "Low ATR" is chosen in hindsight by zooming out, which is lookahead.
- **#53 Quantified Strategies ultimo.** The caption leaves the entry day ambiguous.
- **#54 Quantified Strategies calendar trades.** Execution timing and sizing are missing; some caption numbers are garbled.
- **#55 BacktestedHub TOM.** Exit on the "third or fourth" day; the ATR stop appears only in the description; claims contradict each other.
- **#57 First Candle Rule.** The limit price inside the FVG, the expiry and the minimum FVG size are not stated.
- **#58 One box scalper.** Rejection-candle quality is discretionary.
- **#60 StatOasis NR7.** @ES.D daily, 1 contract per trade (on screen); no stop rule, and the exit fill time is not stated; the filters are sold.
- **#65 Crypto Wizards.** Exit level, hedge ratio and sizing are not stated; parameters eyeballed on the test year.
- **#66 The Rumers.** Swing levels and target are chosen by eye.
- **#68 Trade Your Edge.** "Power bar" and "near" are undefined, and the timeframe is not stated.

## Could not be retrieved

- **#59 efLb5AgFSpM**, AForex "4H Engulfing Strategy Backtest – 90% Win Rate?". The video has **no captions** in any language, and this setup has no speech-to-text fallback. **Nothing was inferred about its content.**

## Method and caveats

- **On-screen frames.**
  - The first pass read captions only.
  - A second pass pulled still frames (1024 px) at timestamps where the transcript pointed at rules, settings or code. That covered 17 videos and about 75 frames.
  - A gap was filled only from text or settings legible in a frame. A frame that showed nothing new left the gap open, and the file says which frames were checked.
  - Two YouTube downloads hit HTTP 403 on the first try; both worked on one retry.
  - **What the frames changed:**
    - **#62 StrategyQuant** and **#63 Hard Numbers** were promoted to YES.
    - **#1 Critical Trading** and **#5 Quant Tactics** moved from too vague to near miss.
    - #61, #67, #25, #26 and #10 near misses gained detail but kept their open gaps.
    - #13, #36, #41, #45, #50 and #60 gained detail but stay too vague.
    - **#20 SoloQuantTrader** (already YES): the code confirms the ATR is a simple average of true range.
    - **#67 QuantPad:** the plug is for QuantPad's own data product. The caption "QuantConnect" was a mishearing.
  - **Checked with nothing new:** #33 KNOWN ISSUE (slide repeats the rules), #10 Honest Tape (no sizing or time zone on screen).
- **Caption sources.**
  - Most transcripts are YouTube **auto-captions**, so numbers can be garbled (flagged where it was obvious, e.g. #54).
  - Fifteen videos defaulted to Arabic or German dub tracks and were re-fetched as the original English track (`en-orig`).
  - #31's English track appears machine-translated.
  - #26 exists only as Hindi auto-captions. The rules quoted from it are **my translation** of those captions, plus the creator's English description.
  - #10 has manual captions.
- **Descriptions.** Rules written in the creator's own video description count as "from the video" and are labelled "description".
- **Spec-quality rule.** YES only if all nine fields are given by the creator.
  - Exchange facts (e.g. SPY closes at 16:00 ET) may be added only when labelled "not from video", and never to supply a missing rule.
  - Results "in R", with a fixed risk per trade, count as a sizing rule.
  - The strict nine-field bar is why only 7 of 67 qualify.
- **Several channels look AI-narrated**: BacktestedHub, QuantPad AI, Hard Numbers, Backtest Reality. Their numbers are reported as claimed, with no independent check.
- **Searching.** Each type was searched separately (`yt-dlp ytsearch8:<query>`), and at least 3 videos were taken per type. Three VWAP videos were added after the first four were all too vague.
- **No rule was added that the video did not state.** Where something is missing it says GAP. The one interpretive step is marked as an assumption in its file: treating "average candle" as ATR(14) for the tweezer tolerance in the Dominic Walsh spec.
