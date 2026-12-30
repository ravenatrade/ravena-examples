# Return from the Bollinger band

Enters when price closes back inside the band after a close outside, and leaves at the middle line.

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/return-from-the-bollinger-band) [![Run backtest](https://ravena.trade/badge/backtest.svg)](https://ravena.trade/community/return-from-the-bollinger-band#run)

![The script on invented prices](preview.png)

The picture uses invented prices. It shows what the script draws, not a result.

## Settings

| Setting | Default |
|---|---|
| Length | `20` |
| Band width | `2.0` |

## Limits

- It enters and leaves on closed candles. A live order gets a different price.
- Costs decide whether a small effect is left. Test with your own fees.
- One coin and one period prove nothing. Try others before you believe it.

## Learn more

[Strategy optimization without curve fitting](https://ravena.trade/academy/strategy-optimization)
