indicator("Pullback in a rising trend", overlay=True)
# Only buys while the long average rises, after price dipped to the short one.
slow = input("Trend length", 200, min=20)
fast = input("Pullback length", 20, min=3)

trend = ta.ema(df.close, slow)
line = ta.ema(df.close, fast)
rising = (df.close > trend) & (trend > trend.shift(10))

touched = (df.low <= line).rolling(3).max() > 0
buy = rising & touched & ta.crossover(df.close, line)
sell = ta.crossunder(df.close, ta.ema(df.close, fast * 2))

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(trend, "Trend", color="#8b8f98")
plot(line, "Pullback line", color="#C99A54")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
