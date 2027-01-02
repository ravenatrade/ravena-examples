# RAVENA · Crypto trading examples

**27 Python scripts · 3 Pine scripts · MIT licensed**

Explore how a trading rule behaves on a chart. Each example includes source code, a preview, adjustable settings and a note on where the method can fail.

**[Run a free BTC backtest →](https://ravena.trade/try?idea=rsi&run=1&utm_source=github&utm_medium=readme&utm_campaign=first_test)** &nbsp; · &nbsp; [Compare RSI and MACD](https://ravena.trade/try?compare=rsi,macd&run=1&utm_source=github&utm_medium=readme&utm_campaign=compare) &nbsp; · &nbsp; [Developer docs](https://ravena.trade/developers)

No account needed for the two tests above. The scripts below run without an account too: open one and press Run. An account is needed only to save or change the code. Python examples use RAVENA's chart functions and won't run directly with a standard Python interpreter.

### [Wyckoff & old-school breakouts · 23 wins and still down?](research/wyckoff-clock/)

Three futures markets, 30,000 hourly bars. See why a SOL reclaim won more than half the time and still lost on average. [Run in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-examples?file=research/wyckoff-clock/strategy.py) · [Results](research/wyckoff-clock/results.csv)

### [Volume Profile III · Is Bitcoin’s point of control a price magnet?](research/profile-mirror/)

In 829 twelve-hour windows, Bitcoin touched the estimated POC first 215 times. An equally distant mirror level came first 273 times. [Run the mirror test in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-examples?file=research/profile-mirror/strategy.py) · [Inspect the counts](research/profile-mirror/counts.csv)

### [Volume Profile II · Six lessons from 288 SOL observations](research/profile-field-notes/)

[Run the script in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-test?file=ravena-research/volume-profile-field-notes-sol-288-observations-6c0ad14d/strategy.py) · [Inspect the counts](research/profile-field-notes/counts.csv)

### Volume Profile · Three studies from RAVENA

Does price return to value after a failed break of yesterday’s high? Each article includes the original RAVENA output and a way to rerun the experiment.

1. [Bitcoin: How 79 breaks became 23 matched sweeps](research/volume-profile/btc/)
2. [Ethereum: The reversal hidden inside a 28% return rate](research/volume-profile/eth/)
3. [Solana: The ten-minute trap](research/volume-profile/sol/)

### RSI vs MACD on BTC and ETH

[Read the four-hour comparison and rerun both tests in RAVENA](research/02-rsi-vs-macd/). MACD lost less on both assets but had a deeper drawdown on ETH.

### Featured research · Do Bitcoin liquidity sweeps lead back to value?

We found 23 matched cases in 51,840 candles. The estimated difference includes zero. [Explore the evidence and run the Python exercise](research/01-liquidity-sweeps/) · [Test another coin](https://ravena.trade/research/sweep-return-to-value?utm_source=github&utm_campaign=sweep01)

[![RAVENA workspace tour featuring AI Desk, Scalp, market overview, Elliott waves, charts and Indicator Lab](assets/ravena.gif)](https://ravena.trade/try?idea=rsi&run=1&utm_source=github&utm_medium=demo&utm_campaign=first_test)

## Your first experiment

1. Open the [RSI test](https://ravena.trade/try?idea=rsi&run=1&utm_source=github&utm_medium=readme&utm_campaign=first_test). Record the trade count and return after costs.
2. Change the entry threshold from 30 to 25. Keep the market, timeframe and exit rule fixed.
3. Pick your settings before opening the final test. Compare the result with holding Bitcoin. A handful of trades is weak evidence.

## Start with the code

[RSI + KDJ in Python](strategies/rsi-kdj) · [EMA cross in Pine](pine-script/ema-cross) · [Session VWAP](scalping/session-vwap) · [Selection bias](research/best-of-many)

[Strategies](#strategies) · [Indicators](#indicators) · [Volume and liquidity](#volume-and-liquidity) · [Intraday](#intraday) · [Elliott Wave](#elliott-wave) · [Pine Script](#pine-script) · [Research](#research)

Choose a script name for its source and limitations, or **Open in RAVENA** to inspect it on the web. The tour and the previews use simulated prices. These are educational examples, not trading advice.

## Strategies

| Script | What it does | Workspace |
|---|---|---|
| [Breakout with a trailing exit](strategies/breakout) | Buys a close above the highest price of the last 40 candles and leaves below the lowest of the last 20. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/breakout-with-a-trailing-exit) |
| [RSI and KDJ turning up together](strategies/rsi-kdj) | RSI was low, then J crosses above D. Both lengths can be changed. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/rsi-and-kdj-turning-up-together) |
| [Pullback in a trend](strategies/trend-pullback) | Waits for a rising trend, then for a dip to the short average, and enters when price turns up again. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/pullback-in-a-trend) |
| [Return from the Bollinger band](strategies/bollinger-return) | Enters when price closes back inside the band after a close outside, and leaves at the middle line. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/return-from-the-bollinger-band) |
| [Supertrend, followed honestly](strategies/supertrend-follow) | Stays with the Supertrend direction and changes sides only after a closed candle. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/supertrend-followed-honestly) |
| [MACD above the zero line](strategies/macd-zero) | Takes MACD crosses only when the larger direction agrees, which removes most of the noise. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/macd-above-the-zero-line) |
| [Donchian channel, the turtle way](strategies/donchian-turtle) | Enters on a new extreme of 20 candles and leaves on an extreme of 10 in the other direction. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/donchian-channel-the-turtle-way) |
| [Stochastic with a trend filter](strategies/stoch-trend) | Buys a stochastic turn from below 20, but only while price is above its long average. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/stochastic-with-a-trend-filter) |
| [Distance from the average, measured](strategies/zscore-revert) | Enters when price is unusually far below its average and leaves when it is back. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/distance-from-the-average-measured) |

## Indicators

| Script | What it does | Workspace |
|---|---|---|
| [RSI divergence without looking ahead](indicators/divergence) | Marks a divergence on the candle on which you could really have known it. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/rsi-divergence-without-looking-ahead) |
| [Volatility squeeze](indicators/squeeze) | Shows when the Bollinger bands lie inside the Keltner channel, and in which direction momentum points. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/volatility-squeeze) |
| [Trailing stop from ATR](indicators/atr-stop) | A stop that follows price at a distance of several average candles and never moves back. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/trailing-stop-from-atr) |
| [High and low of the day before](indicators/day-levels) | Yesterday's high and low on every chart below one day, with a mark when price breaks one. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/high-and-low-of-the-day-before) |
| [Engulfing candles that matter](indicators/engulfing) | Engulfing candles, but only when they are larger than normal and appear after a real move. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/engulfing-candles-that-matter) |
| [Hull average with turning points](indicators/hull-turn) | A fast, smooth average that changes its mark when its slope changes. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/hull-average-with-turning-points) |

## Volume and liquidity

| Script | What it does | Workspace |
|---|---|---|
| [Liquidity sweep and return](order-flow/sweep) | Marks candles that went beyond an old extreme with volume and closed back inside. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/liquidity-sweep-and-return) |
| [Unusual volume](order-flow/volume-spike) | Marks candles with far more volume than usual and shows how many times normal it was. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/unusual-volume) |
| [Volume for this hour of the day](order-flow/relative-volume-hour) | Compares volume with the same hour of earlier days, because three in the morning is not noon. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/volume-for-this-hour-of-the-day) |

## Intraday

| Script | What it does | Workspace |
|---|---|---|
| [Session VWAP with bands](scalping/session-vwap) | The average price paid since the start of a session you choose, with bands. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/session-vwap-with-bands) |
| [Opening range breakout](scalping/opening-range) | Takes the range of the first hours of the UTC day and follows the first close outside it. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/opening-range-breakout) |

## Elliott Wave

| Script | What it does | Workspace |
|---|---|---|
| [Swing highs and lows without repainting](elliott-wave/swing-points) | Marks a turning point on the candle on which it was confirmed, not on the turning point itself. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/swing-highs-and-lows-without-repainting) |
| [Wave oscillator for Elliott counts](elliott-wave/wave-oscillator) | The difference of two averages. Wave 3 usually has its extreme, wave 5 often less. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/wave-oscillator-for-elliott-counts) |
| [Fibonacci of the last swing](elliott-wave/fib-retrace) | Draws the usual retracement area of the last confirmed swing and moves on when a new one appears. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/fibonacci-of-the-last-swing) |

## Pine Script

| Script | What it does | Workspace |
|---|---|---|
| [EMA cross in Pine Script](pine-script/ema-cross) | Two moving averages and a mark where they cross. A good first script to change. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/ema-cross-in-pine-script) |
| [RSI with two levels in Pine Script](pine-script/rsi-simple) | The classic RSI with levels you can change. Good for a first comparison with Python. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/rsi-with-two-levels-in-pine-script) |
| [Volume-weighted cross in Pine Script](pine-script/vwma-cross) | An average weighted by volume against a simple one. The gap shows where volume agreed. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/volume-weighted-cross-in-pine-script) |

## Research

| Script | What it does | Workspace |
|---|---|---|
| [Position inside the range](research/range-position) | Where price stands between the highest and the lowest price of the last candles, from 0 to 100. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/position-inside-the-range) |
| [Trend or noise?](research/efficiency) | Kaufman's efficiency ratio: how much of all movement went in one direction. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/trend-or-noise) |
| [The best of many useless strategies](research/best-of-many) | Twenty strategies that trade at random, and the best of them. It looks like skill and is luck. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/the-best-of-many-useless-strategies) |
| [What came after a low RSI?](research/after-low-rsi) | Measures what price did after each low RSI and compares it with any other moment. | [![Open in RAVENA](https://ravena.trade/badge/open.svg)](https://ravena.trade/community/what-came-after-a-low-rsi) |

## How to use them

1. Press the button. You can read the script and its settings there.
2. Run it on live candles. The Python runs in your own browser.
3. Change a setting and look at what happens. Then test it on another coin.

No account is needed to run a script. Strategies show the result after costs, holding, the deepest fall and the number of trades. The Python scripts use the functions of RAVENA (`indicator`, `input`, `plot`, `marker`, `ta`), so they do not run as normal Python files. All words are in the [documentation](https://ravena.trade/docs).

## Ideas and mistakes

Found a mistake, or know a script that is missing? [Open an issue](https://github.com/ravenatrade/ravena-examples/issues/new). Pull requests with a short explanation and an honest limit are welcome.

## Your own project

[Make this button](https://ravena.trade/developers/badge) for your README. Add the topics `ravena` and `trading`, and your repository appears under public projects on RAVENA.

## Learn

- [From GitHub to RAVENA](https://ravena.trade/academy/path/github), five short lessons
- [How to backtest a crypto strategy](https://ravena.trade/academy/how-to-backtest-a-crypto-strategy)
- [Market questions, answered with data](https://ravena.trade/research)

## Founder and developer

**[Ali Shojae Zadeh](https://github.com/alishojay)** founded and built [RAVENA](https://ravena.trade) in Canada. He has 15 years of trading experience, including 8 years in cryptocurrency markets. He designed the platform to help traders and developers inspect a trading rule, change its assumptions and test the result in a browser.

## Licence

MIT. Use the scripts, change them and publish your version.
