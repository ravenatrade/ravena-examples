indicator("RSI and KDJ turning up together", overlay=False)
rsi_len = input("RSI length", 14, min=2)
kdj_len = input("KDJ length", 9, min=2)
smooth = input("KDJ smoothing", 3, min=1)
low_rsi = input("RSI is low below", 35, min=1, max=50)

rsi = ta.rsi(df.close, rsi_len)

# KDJ: where the close lies in the range of the last candles, smoothed twice
lo = ta.lowest(df.low, kdj_len)
hi = ta.highest(df.high, kdj_len)
rsv = 100 * (df.close - lo) / (hi - lo).replace(0, np.nan)
k = rsv.ewm(alpha=1 / smooth, adjust=False).mean()
d = k.ewm(alpha=1 / smooth, adjust=False).mean()
j = 3 * k - 2 * d

was_low = rsi.rolling(5).min() < low_rsi       # RSI was low within the last five candles
buy = was_low & ta.crossover(j, d)             # and J turns up through D
sell = ta.crossover(rsi, 60) | ta.crossunder(j, d)

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(rsi, "RSI", color="#C99A54")
plot(j, "J", color="#5b9d8b")
plot(d, "D", color="#8b8f98")
hline(low_rsi, "Low")
marker(buy, "B", position="below", shape="arrowUp")
