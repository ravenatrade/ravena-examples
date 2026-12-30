# Stochastic with a trend filter

Buys a stochastic turn from below 20, but only while price is above its long average.

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/stochastic-with-a-trend-filter) [![Run backtest](https://ravena.trade/badge/backtest.svg)](https://ravena.trade/community/stochastic-with-a-trend-filter#run)

![The script on invented prices](preview.png)

The picture uses invented prices. It shows what the script draws, not a result.

## Settings

| Setting | Default |
|---|---|
| Stochastic length | `14` |
| Trend length | `100` |

## Limits

- It enters and leaves on closed candles. A live order gets a different price.
- Costs decide whether a small effect is left. Test with your own fees.
- One coin and one period prove nothing. Try others before you believe it.
