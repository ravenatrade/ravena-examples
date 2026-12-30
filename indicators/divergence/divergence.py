indicator("RSI divergence", overlay=False)
length = input("RSI length", 14, min=2)
side = input("Candles on each side of a turn", 5, min=2)
far = input("Longest distance between two lows", 60, min=10)

rsi = ta.rsi(df.close, length)
bull = pd.Series(False, index=df.index)
bear = pd.Series(False, index=df.index)

lows = df.low.values
highs = df.high.values
r = rsi.values
last_low = last_high = None

for i in range(side * 2, len(df)):
    p = i - side                               # the possible turn; it is confirmed only now, at candle i
    if lows[p] == lows[p - side:i + 1].min():
        if last_low is not None and p - last_low <= far and lows[p] < lows[last_low] and r[p] > r[last_low]:
            bull.iloc[i] = True                # lower price, higher RSI
        last_low = p
    if highs[p] == highs[p - side:i + 1].max():
        if last_high is not None and p - last_high <= far and highs[p] > highs[last_high] and r[p] < r[last_high]:
            bear.iloc[i] = True                # higher price, lower RSI
        last_high = p

plot(bull.astype(float), "Bullish divergence", color="#22a67c", hidden=True)
plot(bear.astype(float), "Bearish divergence", color="#F0566A", hidden=True)
plot(rsi, "RSI", color="#C99A54")
hline(70, "High")
hline(30, "Low")
marker(bull, "D+", position="below", shape="arrowUp")
marker(bear, "D-", position="above", shape="arrowDown")
