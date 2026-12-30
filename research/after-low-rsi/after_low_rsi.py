indicator("What came after a low RSI", overlay=False)
# Counts how often price was higher some candles later: after a low RSI, and after any candle.
length = input("RSI length", 14, min=2)
low = input("RSI below", 30, min=5, max=50)
later = input("Candles later", 10, min=1)

rsi = ta.rsi(df.close, length)
event = ta.crossunder(rsi, low)
rose = (df.close > df.close.shift(later)).astype(float)
rose[df.close.shift(later).isna()] = np.nan
was = event.shift(later).fillna(False).astype(bool)      # the result is counted only when it is known

plot((rose.where(was).expanding(5).mean() * 100).ffill(), "Higher after a low RSI, percent", color="#C99A54", width=2)
plot(rose.expanding(50).mean() * 100, "Higher after any candle, percent", color="#8b8f98")
hline(50)
