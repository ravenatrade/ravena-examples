indicator("Trend line that follows with ATR", overlay=True)
length = input("ATR length", 14, min=2)
mult = input("Distance in ATR", 3.0, min=0.5)

atr = ta.atr(df, length)
top = ta.highest(df.high, 22)
stop = top - mult * atr                  # hangs below the highest price, like a chandelier

buy = ta.crossover(df.close, ta.ema(df.close, 50))
sell = ta.crossunder(df.close, stop.shift(1))

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(stop, "Stop", color="#C99A54")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
