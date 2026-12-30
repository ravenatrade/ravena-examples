indicator("Automatic Fibonacci of the last range", overlay=True)
length = input("Range of candles", 120, min=20)

hi = ta.highest(df.high, length).shift(1)
lo = ta.lowest(df.low, length).shift(1)
size = hi - lo

plot(hi, "1.0", color="#8b8f98")
plot(hi - 0.382 * size, "0.382", color="#C99A54")
plot(hi - 0.5 * size, "0.5", color="#C99A54")
plot(hi - 0.618 * size, "0.618", color="#C99A54", width=2)
plot(lo, "0.0", color="#8b8f98")
