indicator("Liquidity sweep and return", overlay=True)
n = input("Candles that make the low", 30, min=5)
times = input("Volume at least this many times normal", 1.3, min=0.5)

low = ta.lowest(df.low, n).shift(1)
high = ta.highest(df.high, n).shift(1)
normal = ta.sma(df.volume, 20).shift(1)

below = (df.low < low) & (df.close > low)       # went under the old low and closed back above it
above = (df.high > high) & (df.close < high)
busy = df.volume > normal * times

buy = below & busy
sell = above & busy

plot(buy.astype(float), "Swept a low", color="#22a67c", hidden=True)
plot(sell.astype(float), "Swept a high", color="#F0566A", hidden=True)
plot(low, "Old low", color="#8b8f98")
plot(high, "Old high", color="#8b8f98")
marker(buy, "sweep", position="below", shape="arrowUp")
marker(sell, "sweep", position="above", shape="arrowDown")
