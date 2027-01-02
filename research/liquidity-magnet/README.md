# Does liquidity pull price, or do we remember the hits?
**RAVENA Research · Episode 02 · Pilot protocol v0.1 · 2 January 2027**

Imagine a chart with two nearly identical highs. Cover the next twelve candles. Would you bet that price reaches those highs before it travels the same distance down? Now erase the second high. Would your answer change?

## Rules fixed before the pilot

- Pilot only: BTCUSDT, Binance futures, 1h, 5,000 closed bars ending at the 2026-12-31 23:00 UTC candle. Record actual timestamps and reject gaps. This period is development data.
- At bar 47 and every 12 bars thereafter, use only the 48 bars ending at that close. Take the nearer of the highest high and lowest low. Skip equal distances and zero distance. No second chance on the far side.
- Scale = arithmetic mean of the last 14 true ranges (including the decision bar). Keep distances from 0.5 to 2 scales inclusive. Repeated = at least two bars within 0.10 scales of the chosen extreme separated by at least six indices. Single = exactly one such bar. Exclude adjacent-only clusters.
- Freeze that extreme and its exact price reflection around the close. Score the next 12 high/low ranges. A first touch requires the level to lie inside the candle. Keep same-bar first touches and neither separately. Do not infer the intrabar path.
- Primary descriptive score = (extreme first − reflection first) / all eligible windows. Report repeated and single separately. Also show the decisive-only fraction. Neither score is a strategy return.
- A positive score alone cannot establish a repetition effect. The reflection may sit inside the old range. Compare repeated against single under matched conditions before any headline claim.

## Expansion gate

Plan ten USDT futures (BTC, ETH, SOL, BNB, XRP, DOGE, ADA, LINK, AVAX, LTC) × 15m, 1h, 4h, 1d × up to 10,000 bars. Listing dates limit history, especially daily. Publish actual counts, exclude pilot overlap from confirmatory data and lock the date grid before expansion. Timeframes overlap and coins co-move.

For the main comparison, match within asset, interval, direction, distance band [0.5,1) or [1,2], and sign of the 24-bar move. Weight stratum differences by the smaller group count. Report unmatched counts. Resample synchronized calendar blocks across assets for uncertainty. Reserve fresh dates for validation. No significance claim from this pilot.

## What a wick cannot tell us

OHLC bars locate candidate levels. They cannot reveal resting orders, hidden stops, liquidations or intent. A separate order-book study would require snapshots recorded before the move. Spot, POC and post-sweep reversals belong in separate follow-ups.

[Read the BTC feasibility result](pilot.md) · [Open the script in RAVENA](https://ravena.trade/open/github/ravenatrade/ravena-examples?file=research/liquidity-magnet/strategy.py)
