# The candle that fooled us
**RAVENA Research · Field notes 01–02 · 2 January 2027**

A trader sees SOL break support and close back above it. Twelve hours later the long is ahead. That happened in **23 of 44** late-sample cases after a cost allowance. Take every one of those signals with equal notional and the average was **−29.10 basis points**. How can both be true?

[Open the experiment in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-examples?file=research/wyckoff-clock/strategy.py) · [Python](strategy.py) · [All 36 result rows](results.csv)

## 01 / What goes wrong when we turn Wyckoff into one candle?

Imagine covering the right half of a chart. A wick under a visible low is easy to identify. Calling it accumulation requires much more evidence. The [Wyckoff method](https://www.wyckoffanalytics.com/wyckoff-method/) considers the surrounding trading range, supply and subsequent tests. We examined the shortcut a coder might take when turning that story into a signal.

We froze the lowest low of the preceding 24 completed hours. When price traded below that floor, we separated closes back above it from closes at or below it. **Both groups were measured long**. That gives the reclaim a demanding comparison. If closing back inside matters, buying after the reclaim should look better than buying after the unresolved break.

### The missing advantage

Mean 12-hour returns in basis points after a hypothetical 10 bp round trip. Each cell includes its event count. 100 bp = 1%.

| Market | Early reclaim | Early unresolved | Late reclaim | Late unresolved |
|---|---:|---:|---:|---:|
| BTC | −11.17 (84) | −17.25 (95) | −59.71 (45) | +3.73 (43) |
| ETH | −18.98 (101) | +18.77 (74) | −60.42 (42) | +70.33 (35) |
| SOL | −40.58 (102) | +46.58 (83) | −29.10 (44) | −12.39 (39) |

In the later block the reclaim trailed the unresolved break in all three markets. ETH had the widest gap, **130.75 bp**. Even before costs, the mean reclaim return was negative in each late sample. These events occurred at different times. A sharper selloff followed by a bounce could explain the contrast, and the test cannot identify who traded or why.

**Back to SOL.** The median net outcome was +5.46 bp. The combined losses outweighed the wins. Counting green outcomes alone hides that imbalance. The aggregate results cannot tell us whether one crash or several losses drove it.

**Could low volume rescue the signal?** We split reclaims at the median volume of the prior 24 bars. Only 2 BTC, 1 ETH and 4 SOL cases in the later sample were below it. Seven observations are too few to settle that question. A quiet retest after the break is a separate hypothesis.

## 02 / Can old-school traders win in crypto?

A price series can test an old rule. Studying experienced traders themselves would require verified trading histories, experience labels and comparable exposure, including traders who quit. Here we test one piece of the old trend-following toolkit. Buy after a close above the previous 24 hourly highs and hold for 12 hours.

| Market | Early mean net | Late positive | Late gross mean | Late net mean | Late net median | Late clock benchmark, net |
|---|---:|---:|---:|---:|---:|---:|
| BTC | −3.72 | 17/44 | +10.63 | +0.63 | −28.51 | −26.20 |
| ETH | −3.05 | 11/37 | −40.11 | −50.11 | −51.69 | −24.51 |
| SOL | −10.89 | 18/41 | +2.26 | −7.74 | −46.44 | −29.74 |

BTC tells the reverse of the SOL story. Only 17 of 44 breakouts finished positive after costs, yet the mean barely cleared zero. An extra basis point of cost would turn it negative. SOL beat its clock benchmark while losing money on average. ETH lagged its benchmark. **There was no consistent positive net mean across assets and periods.**

A fair next experiment would test exits. A fixed 12-hour clock cuts off long trends, which may be precisely what a trend follower wants to keep. Freeze a trailing-exit rule and evaluate it on fresh dates before drawing conclusions.

## Reproduce the study

1. Open [RAVENA Indicator Lab](https://ravena.trade/indicator-lab), select Python indicator and paste [the script](strategy.py). The chart shows the floor. The console prints the study.
2. Choose Binance futures and run BTCUSDT, ETHUSDT and SOLUSDT separately at 1h, 10,000 closed bars each. Use Dec 31 2026 at 23:59 New York time or the local equivalent. Verify the actual bar opens below.
3. Match the WINDOW line. Each run returned **1762776000 to 1798772400** (10 Nov 2025 12:00 to 1 Jan 2027 03:00 UTC), with 9,999 consecutive 3,600-second steps. This is a transcription of Lab summaries. The exchange candles are fetched again on replay.
4. ROW prints start index (24 or 7000), group, count, positive net count, mean gross, mean net and median net in bp. Groups 0–5 are reclaim, unresolved, below-median reclaim, remaining reclaim, breakout and clock. Groups 2 and 3 partition group 0.

### Execution and limits

- First 7,000 bars and final 3,000 bars split chronologically. First 24 bars supply context. Later signals can look back across the split. No outcome crosses it. Both blocks were viewed together, so this is exploratory.
- A low breach takes priority over an upside breakout on the same bar. All three signal types share a 12-bar cooldown per market, reset at the split. This can suppress later signals. The clock benchmark enters independently every 12 bars from each block’s first eligible signal index.
- Enter at the next open and exit at the close of bar 12. Gross bp = 10,000 × (exit / entry − 1). Subtract 10 bp once. No leverage, stop, funding, liquidation or separate fill model. Equal-event means measure price moves, not compounded account returns.
- One venue, three correlated assets and a single horizon. Benchmarks are descriptive, with no matched regimes or significance claim. Full Wyckoff sequences and trader experience remain untested.

**Try one change.** Keep the dates and threshold fixed. Replace the instant reclaim with a second, lower-volume test. Decide the entry time before looking at returns and share your counts alongside the result.
