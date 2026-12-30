indicator("Quiet market finder", overlay=False)
# Low readings mean that the bands are narrower than usual. Quiet times end, but the direction is not known.
length = input("Band length", 20, min=5)
look = input("Compare with the last candles", 200, min=30)

width = 4 * ta.stdev(df.close, length) / ta.sma(df.close, length) * 100
rank = width.rolling(look).rank(pct=True) * 100

plot(rank, "Width compared with the past", color="#C99A54")
hline(10, "Very quiet")
hline(90, "Very wide")
marker(ta.crossunder(rank, 10), "quiet", position="above", shape="circle")
