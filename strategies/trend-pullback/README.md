# Pullback in a trend

Waits for a rising trend, then for a dip to the short average, and enters when price turns up again.

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/pullback-in-a-trend) [![Run backtest](https://ravena.trade/badge/backtest.svg)](https://ravena.trade/community/pullback-in-a-trend#run)

![The script on invented prices](preview.png)

The picture uses invented prices. It shows what the script draws, not a result.

## Settings

| Setting | Default |
|---|---|
| Trend length | `200` |
| Pullback length | `20` |

## Limits

- It enters and leaves on closed candles. A live order gets a different price.
- Costs decide whether a small effect is left. Test with your own fees.
- One coin and one period prove nothing. Try others before you believe it.

## Learn more

[Pandas for trading research: the ten lines you need](https://ravena.trade/academy/pandas-for-trading-research)
