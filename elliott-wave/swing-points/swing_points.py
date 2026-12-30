indicator("Confirmed swing highs and lows", overlay=True)
# The mark stands on the candle on which the turn became known, not on the turn itself.
n = input("Candles on each side", 5, min=2)

wide = 2 * n + 1
low_known = df.low.shift(n) == df.low.rolling(wide).min()
high_known = df.high.shift(n) == df.high.rolling(wide).max()

plot(df.low.shift(n).where(low_known).ffill(), "Last swing low", color="#22a67c")
plot(df.high.shift(n).where(high_known).ffill(), "Last swing high", color="#F0566A")
marker(low_known, "low", position="below", shape="circle")
marker(high_known, "high", position="above", shape="circle")
