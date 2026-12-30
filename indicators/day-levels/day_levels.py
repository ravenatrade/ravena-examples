indicator("High and low of yesterday", overlay=True)
day = df.time // 86400                              # days in UTC
high = df.high.groupby(day).max()
low = df.low.groupby(day).min()

prev_high = day.map(high.shift(1))                  # the finished day, never the running one
prev_low = day.map(low.shift(1))

plot(prev_high, "High of yesterday", color="#C99A54")
plot(prev_low, "Low of yesterday", color="#8b8f98")
marker(ta.crossover(df.close, prev_high), "above", position="above", shape="circle")
marker(ta.crossunder(df.close, prev_low), "below", position="below", shape="circle")
