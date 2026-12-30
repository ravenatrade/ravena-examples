indicator("Channel breakout, slow and patient", overlay=True)
n = input("Entry channel", 55, min=5)
m = input("Exit channel", 20, min=3)

top = ta.highest(df.high, n).shift(1)
bottom = ta.lowest(df.low, m).shift(1)
buy = df.high > top
sell = df.low < bottom
buy = buy & ~buy.shift(1).fillna(False).astype(bool)
sell = sell & ~sell.shift(1).fillna(False).astype(bool)

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(top, "Entry channel", color="#C99A54")
plot(bottom, "Exit channel", color="#8b8f98")
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
