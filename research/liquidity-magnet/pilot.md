# Three qualifying levels in 5,000 hours
[RAVENA Indicator Lab replay](https://ravena.trade/open/github/ravenatrade/ravena-examples?file=research/liquidity-magnet/strategy.py) · [Frozen protocol](https://github.com/ravenatrade/ravena-examples/commit/e1f038f63cf55b8ab6440474bec201e5d582d69d) · [Code version](https://github.com/ravenatrade/ravena-examples/commit/17dabe9338d1bf64a191cf231a1ae3fe67821b7f)

**Feasibility run only.** Choose BTCUSDT, Binance futures, 1h, 5,000 bars. Adjust the local end date until the last candle opens at 23:00 UTC on 31 December 2026. Press Run & visualize. The GitHub link imports code, so check the settings separately.

Lab showed 2026-06-06 16:00 through 2026-12-31 23:00 UTC. Fingerprint `02dc9ebf42`. All 4,999 intervals were one hour.

| Group | Windows | Extreme first | Reflection first | Same bar | Neither | Score | Extreme share of decisive cases |
|---|---:|---:|---:|---:|---:|---:|---:|
| Single |166|80|62|0|24|+10.84%|56.34%|
| Repeated |3|2|1|0|0|+33.33%|66.67%|

Lab console, transcribed verbatim:

```
INPUT 5000 1780761600 1798758000 {3600.0: 4999} SINGLE REPEATED SKIP [[80, 62, 0, 24], [2, 1, 0, 0]] [0, 207, 36]
```

412 candidate windows reconcile to 166 single + 3 repeated + 0 distance ties/zero + 207 outside scale bounds + 36 nearby-only clusters. The 207 skips occur before classification, so their repetition status is unknown.

**One reversal of the two successful repeated cases would flip the sign.** No reliable evidence of attraction yet. Do not promote 2/3 as a probability. The single-level result also shows why beating a mirror alone cannot isolate an effect from repetition.

Next gate: freeze v0.1 and count eligibility across the proposed grid without inspecting further outcomes. If sparse, report insufficient coverage. Study any broader definitions separately on development data and reserve untouched dates for testing. Never pick a tolerance by the hit rate.
