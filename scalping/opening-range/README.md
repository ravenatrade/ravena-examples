# Opening range breakout

Takes the range of the first hours of the UTC day and follows the first close outside it.

[![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/opening-range-breakout) [![Run backtest](https://ravena.trade/badge/backtest.svg)](https://ravena.trade/community/opening-range-breakout#run)

![The script on invented prices](preview.png)

The picture uses invented prices. It shows what the script draws, not a result.

## Settings

| Setting | Default |
|---|---|
| Session starts at hour (UTC) | `13` |
| Length of the opening range in hours | `2` |

## Limits

- It enters and leaves on closed candles. A live order gets a different price.
- Costs decide whether a small effect is left. Test with your own fees.
- One coin and one period prove nothing. Try others before you believe it.

## Learn more

[How to replay crypto market data and practise](https://ravena.trade/academy/how-to-replay-crypto-market-data)
