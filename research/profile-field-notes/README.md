# Where does volume matter? Six lessons from one SOL chart

**RAVENA Academy · Volume Profile II** · [Run in Indicator Lab](https://ravena.trade/open/github/ravenatrade/ravena-test?file=ravena-research/volume-profile-field-notes-sol-288-observations-6c0ad14d/strategy.py) · [Original publication](https://github.com/ravenatrade/ravena-test/tree/main/ravena-research/volume-profile-field-notes-sol-288-observations-6c0ad14d) · [Source](profile.py) · [Counts](counts.csv)

Draw a line at the busiest price. Now hide the next six candles. Which fact would change your prediction about a return? A nearby average, an untouched level, or a failed breakout?

Pick your answer before opening the lessons. All six use the same SOLUSDT sample. Several are deliberately imperfect proxies. These are exploratory event counts, not trade returns.

## Reproduce the exercise

In [Indicator Lab](https://ravena.trade/indicator-lab), load the script above or use **Paste Python code** with profile.py. Choose Binance spot, SOLUSDT, 4h. Use the original candle set if available. Press **Run & visualize**, then read **Execution log**. Each pair is [events, eligible observations]. Ignore any generic backtest panel. A rolling reload can change the sample.

The Lab displayed 1,762 bars from 2025-11-10 12:00 through 2026-08-31 00:00 UTC, fingerprint `66ec0528a4`. We left the 738 reserved bars closed. Check your fingerprint before comparing counts. No candle archive is bundled here.

At every sixth bar after a 30-bar warm-up, divide the prior high-low range into 12 equal bins. Assign each bar’s entire volume to its closing bin. The busiest bin’s midpoint is our estimated point of control (POC). Ties go to the lower bin. Freeze it at the observation. A touch means a subsequent bar spans the midpoint within six bars (24 hours). **130 of 288** observations touched. Adjacent lookbacks overlap. This is a single market and repeated comparisons can surface chance patterns.

## 01 · Does VWAP agreement help?

A heavy cluster of closes can pull the volume-weighted average toward the POC. The two measures can agree mechanically. We computed rolling VWAP as the sum of close times volume divided by total volume over the same 30 bars.

| Distance between VWAP and POC | Touches | Rate |
|---|---:|---:|
| At most one bin | 55/107 | 51.4% |
| More than one bin | 75/181 | 41.4% |

The ten-point gap is a reason to examine starting distance. If the current close already sits near the target, any subsequent touch is easier. Match observations on absolute close-to-POC distance divided by bin width before attributing the gap to confluence. [Session VWAP](../../scalping/session-vwap/) resets differently.

## 02 · Is an untouched POC a magnet?

Imagine marking a level after the current candle has already traded through it. Asking whether it trades there again is a different question from asking when an untouched level is first visited.

Exclude current candles that span the midpoint. **62 of 194** remaining observations touched within a day (32.0%). By subtraction, **68 of 94** already-spanning candles saw another touch (72.3%). That large difference shows how much the initial position matters.

This is a one-bar exclusion. A true naked POC experiment would freeze a completed session’s level, track every subsequent bar and retire the level after its first touch. Include expired levels in the denominator.

## 03 · Do thin nodes let price travel faster?

A thin region on a histogram looks like empty space. Test that visual intuition by changing the outcome. Here we ask whether the close six bars later ends at least one bin away from the observation close in either direction.

Of the 265 observations inside the previous range, **105/153** in at-or-above-average volume bins moved that far (68.6%), compared with **76/112** in thinner bins (67.9%). The other 23 closes fell outside the half-open range.

These are density groups rather than local peaks and valleys. A price can cross three bins and return before the last close. To measure speed, record first passage times and keep a separate category for no passage.

## 04 · A failed auction or just a wick?

Freeze the previous 30-bar high. On 19 sampled candles the high exceeded that level. Ten closed back below it. **Five of those ten** revisited POC. Of the nine that closed at or above the old high, **one** revisited it.

A single additional touch changes the second group by 11.1 percentage points. This screen captures a price rejection, not the full auction process. Replay the next bar and require a second close below the old high as a separate experiment. Start the outcome clock only after confirmation.

## 05 · Can candle color stand in for volume delta?

Among the ten rejected highs, **1/3** down candles and **4/7** non-down candles preceded a touch. These are the same ten cases as lesson four. They provide no independent confirmation.

An up candle could contain 60 units of aggressive buying and 40 of aggressive selling, or 40 buying and 60 selling. Its color alone cannot distinguish those illustrative paths. A signed-volume test needs aggressor-classified transactions from the same venue. Aggregate buyer-initiated volume minus seller-initiated volume per bar and flag missing feeds. Keep this question open until those data exist.

## 06 · What remains of an Elliott count without hindsight?

Take closes at offsets 0, 10, 20 and 29 of the prior window. Require a rise, a pullback above the first close, then a new closing high among those four points. The decision uses only completed history.

**5/10** observations with this shape revisited POC versus **125/278** others (45.0%). One changed case would move the first rate by ten points. This coarse shape has no validated Elliott labels. It tests how little evidence can survive a strict definition.

For a real wave study, record pivot confirmation time separately from pivot time. Have two readers label the same truncated chart before seeing the outcome. Report disagreements as well as agreements.

---

**Try it yourself.** Change one assumption, write the prediction first and publish the complete counts with your script. [Study a session-based sweep](https://ravena.trade/academy/volume-profile-liquidity-sweeps) or [explore the earlier series](../volume-profile/btc/).
