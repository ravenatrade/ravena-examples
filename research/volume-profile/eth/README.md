# Ethereum’s 28% return rate hides a reversal

**RAVENA Research · Volume Profile 2/3 · ETH**

![ETH result from RAVENA](https://raw.githubusercontent.com/ravenatrade/ravena-test/main/ravena-research/eth-volume-profile-when-the-sweep-effect-98e6af10/preview.png)

Read the full ETH sample and the sweep looks promising. Read the cases in time order and a different story emerges. The question is whether the apparent advantage survived the most recent observations.

## The same profile rule, two periods

A failed break leaves ETH above yesterday’s value area high (VAH). Does price revisit that boundary within an hour more often than it normally would from a similar distance?

| Cases in chronological order | Sweeps | VAH touched | Comparison | Gap from displayed rates |
|---|---:|---:|---:|---:|
| Older 70% | 27 | 37% | 17% | +20 pp |
| Newest 30% | 12 | 8% | 18% | −10 pp |
| All | 39 | 28% | 17% | +11 pp |

The comparison rate barely moved. The change came mostly from the sweep cases themselves. A reader seeing only the pooled figure would miss that the newest cases trailed their comparison group.

## How fragile is the reversal?

With 12 observations, one additional return changes the recent rate by about **8.3 percentage points**. That is almost as large as the recent gap. The overall range from RAVENA spans **−2 to +25 points** across 18 observed sweep weeks. Neither the pooled difference nor the recent sign change settles the question.

This chronological split is descriptive. We have seen both parts, so neither is an untouched validation set for any rule we design now.

## A fair follow-up

Freeze the rule today. Log the next eligible setup before its outcome is known, including distance to VAH and the time of the first break. Keep unsuccessful cases in the log. Compare the next block with its own matched baseline before experimenting with session filters. Otherwise it is easy to keep tuning until the old pattern reappears.

## Repeat the study in RAVENA

[Open the published run and files](https://github.com/ravenatrade/ravena-test/tree/main/ravena-research/eth-volume-profile-when-the-sweep-effect-98e6af10) · [Run a fresh study](https://ravena.trade/research/sweep-return-to-value) — select **ETH**, 180 days. Check the result heading matches the coin before reading the numbers.

Binance futures, July 5, 2026 through January 1, 2027 as displayed. 51,840 closed five-minute candles, 179 complete UTC days. Profile row size 1. The first break of the previous high must close below that high and above prior VAH. Only the next 12 bars count. Controls are pre-sweep moments at similar distances scaled by yesterday’s average candle. RAVENA resamples whole weeks 1,000 times for the range.

Candle volume cannot reveal the exact distribution of trades inside each bar or who traded. This measures touches, with no entries, stops, fees or profit simulation. A fresh run rolls forward.

**Read the series** · [Bitcoin](../btc/) · [Ethereum](../eth/) · [Solana](../sol/)
