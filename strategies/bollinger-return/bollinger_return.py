indicator("Return into the Bollinger Bands", overlay=True)
length = input("Length", 20, min=5)
width = input("Band width", 2.0, min=0.5)

mid = ta.sma(df.close, length)
dev = ta.stdev(df.close, length)
upper = mid + width * dev
lower = mid - width * dev

buy = ta.crossover(df.close, lower)      # closed below the band before, and back inside now
sell = ta.crossover(df.close, mid)

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(upper, "Upper band", color="#8b8f98")
plot(mid, "Middle", color="#C99A54")
plot(lower, "Lower band", color="#8b8f98")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
