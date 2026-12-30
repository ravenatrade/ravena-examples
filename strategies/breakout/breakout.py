indicator("Breakout with a trailing exit", overlay=True)
# Buy when a candle closes above the highest price of the last N candles.
# Sell when one closes below the lowest price of the last M candles.
n = input("Breakout length", 40, min=5)
m = input("Exit length", 20, min=3)

top = ta.highest(df.high, n).shift(1)     # shift(1): only candles that were already closed
low = ta.lowest(df.low, m).shift(1)

buy = ta.crossover(df.close, top)
sell = ta.crossunder(df.close, low)

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(top, "Highest of the last candles", color="#C99A54")
plot(low, "Lowest of the last candles", color="#8b8f98")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
