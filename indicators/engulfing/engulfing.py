indicator("Engulfing candles with volume", overlay=True)
times = input("Volume at least times normal", 1.2, min=0.5)

body = (df.close - df.open).abs()
normal = ta.sma(df.volume, 20).shift(1)
busy = df.volume > normal * times

up = (df.close > df.open) & (df.close.shift(1) < df.open.shift(1)) & (df.close > df.open.shift(1)) & (body > body.shift(1)) & busy
down = (df.close < df.open) & (df.close.shift(1) > df.open.shift(1)) & (df.close < df.open.shift(1)) & (body > body.shift(1)) & busy

plot(ta.ema(df.close, 50), "EMA 50", color="#8b8f98")
marker(up, "E", position="below", shape="arrowUp")
marker(down, "E", position="above", shape="arrowDown")
