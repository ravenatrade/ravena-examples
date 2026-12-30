indicator("Position inside the range", overlay=False)
length = input("Range of candles", 100, min=10)

hi = ta.highest(df.high, length)
lo = ta.lowest(df.low, length)
place = 100 * (df.close - lo) / (hi - lo).replace(0, np.nan)

plot(place, "Place in the range", color="#C99A54")
hline(80, "Upper part")
hline(50, "Middle")
hline(20, "Lower part")
