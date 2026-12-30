indicator("MACD cross below zero", overlay=False)
# A cross is only used while MACD is still negative, so the move has just begun to turn.
fast = input("Fast", 12, min=2)
slow = input("Slow", 26, min=3)
smooth = input("Signal", 9, min=2)

macd = ta.ema(df.close, fast) - ta.ema(df.close, slow)
signal = ta.ema(macd, smooth)
buy = ta.crossover(macd, signal) & (macd < 0)
sell = ta.crossunder(macd, signal)

plot(buy.astype(float), "Buy signal", color="#22a67c", hidden=True)
plot(sell.astype(float), "Sell signal", color="#F0566A", hidden=True)
plot(macd, "MACD", color="#C99A54")
plot(signal, "Signal", color="#8b8f98")
hline(0)
marker(buy, "B", position="below", shape="arrowUp")
marker(sell, "S", position="above", shape="arrowDown")
