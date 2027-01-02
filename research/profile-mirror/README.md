# Is Bitcoin’s point of control a price magnet?

**RAVENA Research  /  Volume Profile III** · 2 January 2027 · [@alishojay](https://github.com/alishojay) · [RAVENA](https://ravena.trade)

Bitcoin came back to the busiest price band’s midpoint in **426 of 829** tests. That sounds persuasive until you draw one more line. Place it just as far from the current close, on the opposite side, without looking at volume. Bitcoin reached that line **464 times**.

![First touches in 829 windows. POC 215, mirror 273, same hour 127, neither 214.](mirror.svg)

[**Open the experiment in RAVENA**](https://ravena.trade/open/github/ravenatrade/ravena-examples?file=research/profile-mirror/strategy.py) · [Python](strategy.py) · [All 12 result rows](counts.csv) · [Previous issue](../profile-field-notes/)

## Two lines, one clock

Take the very first observation. The candle stamped **13 Nov 2025, 13:00 UTC** closed at **102,282.20 USDT**. Based on the previous 48 hourly candles including that one, the estimated point of control (POC) sat **1,199.51** above the close.

| Level | Price, rounded | What happened over the next 12 hours |
|---|---:|---|
| Estimated POC | 103,481.71 | Never touched |
| Starting close | 102,282.20 | Both targets were fixed here |
| Mirror | 101,082.69 | Touched in the third candle |

On the [RAVENA Indicator Lab](https://ravena.trade/indicator-lab) chart, follow the green POC and amber mirror for twelve bars. At the next reset both lines move. For a fair visual replay, hide the future bars before guessing which line gets touched first.

## A touch and a first touch answer different questions

In the main 24-bin run, the POC was touched **51.4%** of the time and the mirror **56.0%**. Both levels can trade during the same window. To measure order, we kept only the first candle that reached each level and recorded ties separately.

| Period | Windows | POC first | Mirror first | Same hour | Neither |
|---|---:|---:|---:|---:|---:|
| Earlier anchors | 580 | 153 | 193 | 86 | 148 |
| Later anchors | 249 | 62 | 80 | 41 | 66 |
| **Full run** | **829** | **215** | **273** | **127** | **214** |

Of the **488** windows with a clear first touch, the POC came first **44.1%** of the time. Counting every window gives **25.9%**. Both numbers describe the same experiment. The denominator matters.

## Where the difference came from

Equal distance leaves one asymmetry. The POC always lies inside the past range. Its reflection can land outside it. In that case a move toward the mirror requires a break of the old range.

| Position of mirror | Windows | POC first | Mirror first | Mirror lead |
|---|---:|---:|---:|---:|
| Inside the range | 515 | 158 | 179 | 21 |
| Outside the range | 314 | 57 | 94 | 37 |

The outside row is the full run minus the inside subset. **37 of the 58 extra mirror-first outcomes** came from those 314 windows. Inside the range, the gap in *any* touch narrowed to five observations, **359 versus 364**. A useful question for the next chart is whether a return to the POC competes with a breakout or with another price inside the same range.

## Does changing the bin width change the story?

| Bins | POC first | Mirror first | Both inside, POC first | Both inside, mirror first |
|---:|---:|---:|---:|---:|
| 12 | 218 | 271 | 157 | 186 |
| **24** | **215** | **273** | **158** | **179** |
| 48 | 223 | 258 | 162 | 169 |

The mirror led in all three full runs. Inside the range, the lead shrank to seven at 48 bins. The inside subset changes with bin width. These are three views of one price history.

## Reproduce the run

1. Open the [script](strategy.py) in RAVENA Indicator Lab. Select **Exchange history → Binance futures → BTCUSDT → 1h → 10,000 bars**. Use the full dataset and press **Run & visualize**.
2. Check the execution log. The original first and last timestamps were `1762869600` and `1798866000` (11 Nov 2025 14:00 through 2 Jan 2027 05:00 UTC). All 9,999 intervals were 3,600 seconds. A rolling request will move with time. For an exact date match, use that historical slice and verify those timestamps. Exchange revisions can still affect results.
3. For each bin count read the four arrays in order — all, earlier, later, both inside. The six columns are POC first, mirror first, same hour, neither, POC touched, mirror touched. Compare with [counts.csv](counts.csv). The example prints zero-based offsets and uses 12 for a miss.
4. To challenge the result, rerun the unchanged script on ETHUSDT. Record all three resolutions before interpreting any of them.

<details><summary>Calculation details and limits</summary>

Each anchor uses 48 completed hourly bars. Split their low-to-high range into equal price bins. Assign each bar’s full volume to its closing bin, select the largest sum (lower bin wins ties), and take its midpoint. This is a **close-based proxy**. Trade-level volume at price could place the POC elsewhere.

Reflect the midpoint around the anchor close with `mirror = 2 × close − POC`. A touch requires the target to fall within a future candle’s inclusive low–high range. The anchor starts at index 47 and advances by 12. The last potentially incomplete candle is excluded. Forward windows do not overlap, but consecutive profiles share 36 bars. The 70/30 split uses anchor positions and serves as a descriptive check. It is not an independent validation sample.

An hourly candle cannot resolve the sequence of two touches inside that hour. A trend may favor the mirror. This study measures price visits only. It cannot identify whale orders, establish causality or estimate trading profits. No orders, fees or fills were simulated.

</details>

**Bottom line.** On this BTC sample, distance alone gave us a demanding benchmark. Before calling a POC a magnet, draw its mirror and count the times neither line trades.

[Explore the examples](../../) · [RAVENA Academy](https://ravena.trade/academy)
