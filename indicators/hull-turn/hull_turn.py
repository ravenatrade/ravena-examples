indicator("Hull average that changes direction", overlay=True)
length = input("Length", 55, min=5)

h = ta.hma(df.close, length)
buy = ta.crossover(h, h.shift(2))
sell = ta.crossunder(h, h.shift(2))

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(h, "Hull average", color="#C99A54", width=2)
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
