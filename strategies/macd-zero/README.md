# MACD above the zero line

Takes MACD crosses only when the larger direction agrees, which removes most of the noise.

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/macd-above-the-zero-line) [![Run backtest](https://ravena.trade/badge/backtest.svg)](https://ravena.trade/community/macd-above-the-zero-line#run)

![The script on invented prices](preview.png)

The picture uses invented prices. It shows what the script draws, not a result.

## Settings

| Setting | Default |
|---|---|
| Fast | `12` |
| Slow | `26` |
| Signal | `9` |

## Limits

- It enters and leaves on closed candles. A live order gets a different price.
- Costs decide whether a small effect is left. Test with your own fees.
- One coin and one period prove nothing. Try others before you believe it.
