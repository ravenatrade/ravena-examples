# Does Bitcoin return to value after a liquidity sweep?

[Run the rolling study](https://ravena.trade/research/sweep-return-to-value?utm_source=github&utm_campaign=sweep01) · [Try the interactive lesson](https://ravena.trade/academy/volume-profile-liquidity-sweeps) · [Inspect the chart indicator](https://ravena.trade/community/yesterday-s-value-area-and-sweeps)

## What we observed on December 31, 2026

The [recorded run](results.json) used 51,840 closed five-minute BTCUSDT Binance Futures candles. On each eligible UTC day, look at the first candle above the previous high. Did it close below that high but above the estimated top of yesterday’s value area? If so, count a touch of that boundary over the **next** twelve bars. Ignore the sweep candle itself.

Of 25 qualifying events, two lacked comparable observations. Across the remaining 23 events in 15 weeks, the touch rate was **30%** versus **20%** for ordinary moments at similar distances above value. The tool resampled whole weeks 1,000 times. Its estimated difference ranged from **−4 to +24 percentage points**. Zero remains plausible. These are rounded touch rates. A profitable trade would require a separate test with entries, exits and costs.

## Run a small experiment locally

From the repository root, run `python3 research/01-liquidity-sweeps/experiment.py`. No dependencies or API keys are required.

[Read the classifier](indicator.py) and [inspect the comparison](experiment.py). Replace the invented bars with one complete UTC day of consecutive five-minute bars. Supply the prior high and value area high from the previous day, then choose your matching tolerance before looking at outcomes.

The exercise uses a fixed tolerance and excludes control windows that reach the sweep. The website scales distances by the previous day's average candle and estimates volume by price from candles. The exercise does not reconstruct the website's historical data or bootstrap. The live window moves forward.

**Try a replication.** Change only the market. Report the dates, matched count, excluded count, baseline and uncertainty range in a GitHub issue. Include inconclusive results too.
