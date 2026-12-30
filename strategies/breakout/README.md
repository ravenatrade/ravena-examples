# Breakout with a trailing exit

Buys a close above the highest price of the last 40 candles and leaves below the lowest of the last 20.

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/breakout-with-a-trailing-exit) [![Run backtest](https://ravena.trade/badge/backtest.svg)](https://ravena.trade/community/breakout-with-a-trailing-exit#run)

![The script on invented prices](preview.png)

The picture uses invented prices. It shows what the script draws, not a result.

## Settings

| Setting | Default |
|---|---|
| Breakout length | `40` |
| Exit length | `20` |

## Limits

- It enters and leaves on closed candles. A live order gets a different price.
- Costs decide whether a small effect is left. Test with your own fees.
- One coin and one period prove nothing. Try others before you believe it.

## Learn more

[How to backtest a crypto strategy without fooling yourself](https://ravena.trade/academy/how-to-backtest-a-crypto-strategy)
