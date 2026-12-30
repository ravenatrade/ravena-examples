indicator("Session VWAP with bands", overlay=True)
start = input("Session starts at hour (UTC)", 0, min=0, max=23)
width = input("Band width", 2.0, min=0.5)

price = (df.high + df.low + df.close) / 3
day = (df.time - start * 3600) // 86400          # a new number at every session start

pv = (price * df.volume).groupby(day).cumsum()
vol = df.volume.groupby(day).cumsum()
vwap = pv / vol
spread = ((price ** 2 * df.volume).groupby(day).cumsum() / vol - vwap ** 2).clip(lower=0) ** 0.5

plot(vwap, "Session VWAP", color="#C99A54", width=2)
plot(vwap + width * spread, "Upper band", color="#8b8f98")
plot(vwap - width * spread, "Lower band", color="#8b8f98")
