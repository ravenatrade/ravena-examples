indicator("How direct is the move", overlay=False)
# 100 means a straight line. Near 0 price travelled a lot and got nowhere.
length = input("Length", 20, min=3)

way = df.close.diff().abs().rolling(length).sum()
gain = (df.close - df.close.shift(length)).abs()
direct = 100 * gain / way.replace(0, np.nan)

plot(direct, "Directness", color="#C99A54")
plot(ta.sma(direct, length), "Average", color="#8b8f98")
hline(30, "Sideways below")
