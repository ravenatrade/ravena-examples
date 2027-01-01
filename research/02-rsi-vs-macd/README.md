# RSI vs MACD on Bitcoin and Ethereum

[Run BTC in RAVENA](https://ravena.trade/try?compare=rsi,macd&coin=BTC&tf=4h&run=1) · [Run ETH in RAVENA](https://ravena.trade/try?compare=rsi,macd&coin=ETH&tf=4h&run=1)

Would buying a recovery from oversold conditions have lost less than following momentum? In this sample, the MACD rule lost less on both assets. On Ethereum it also suffered the deeper drawdown.

## How we tested

We ran both rules in RAVENA Free Test using Compare on Binance spot, four-hour candles, November 10, 2025 through August 31, 2026 as displayed. Each side includes a 0.04% fee and 0.02% slippage.

- Buy the dip when RSI(14) crosses up through 30. Exit when it crosses down through 60.
- Buy when MACD(12, 26, 9) crosses above its signal line. Exit on the opposite cross.

## Results from RAVENA Compare

| Asset | Rule | Net return | Trades | Deepest fall | Profitable windows | Buy and hold |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| BTC | RSI | −23.4% | 9 | −32.8% | 1/4 | −25.6% |
| BTC | MACD | −1.6% | 60 | −21.4% | 1/4 | −25.6% |
| ETH | RSI | −25.3% | 9 | −44.9% | 1/4 | −30.7% |
| ETH | MACD | −15.4% | 62 | −46.4% | 1/4 | −30.7% |

## What the headline misses

On ETH, MACD finished 9.9 percentage points ahead of RSI but its deepest fall was 1.5 points worse. A trader looking only at final returns would miss that tradeoff. Each rule was profitable in only one of four windows per asset. Nine RSI trades per asset give us little evidence for ranking the rules. Both assets fell over the period, so this comparison cannot tell us how the rules behave in a rising market.

## Reproduction notes

These are historical readings transcribed from Compare. The links rerun the settings with available data. They do not pin the original candles. In two checks, opening the BTC MACD single test changed the displayed end date to August 30 and buy-and-hold to −26.1%. We kept every row on the Compare basis. The final holdout was left unopened.

Try changing only the timeframe and record whether the return and drawdown rankings both persist. Treat this as exploratory research.

[More RAVENA examples](../../)
