indicator("Unusual volume", overlay=False)
length = input("Normal volume over candles", 50, min=10)
times = input("Mark from times normal", 3.0, min=1.0)

normal = ta.sma(df.volume, length).shift(1)
ratio = df.volume / normal

up = (ratio > times) & (df.close > df.open)
down = (ratio > times) & (df.close <= df.open)

plot(ratio, "Times normal", color="#C99A54", style="columns")
hline(times, "Unusual")
marker(up, "", position="below", shape="arrowUp")
marker(down, "", position="above", shape="arrowDown")
