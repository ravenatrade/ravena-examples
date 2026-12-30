indicator("Opening range breakout", overlay=True)
start = input("Session starts at hour (UTC)", 13, min=0, max=23)
hours = input("Length of the opening range in hours", 2, min=1, max=8)

hour = (df.time // 3600) % 24
day = (df.time - start * 3600) // 86400
opening = ((hour - start) % 24) < hours

top = df.high.where(opening).groupby(day).cummax().groupby(day).ffill()
bottom = df.low.where(opening).groupby(day).cummin().groupby(day).ffill()

buy = ~opening & ta.crossover(df.close, top)
sell = ta.crossunder(df.close, bottom) | (opening & ~opening.shift(1).fillna(False).astype(bool))

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(top, "Top of the range", color="#C99A54")
plot(bottom, "Bottom of the range", color="#8b8f98")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
