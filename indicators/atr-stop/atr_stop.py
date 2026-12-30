indicator("Where a normal stop would be", overlay=True)
# Two lines that show how far price usually moves. A stop closer than this is often hit by noise.
length = input("ATR length", 14, min=2)
mult = input("Distance in ATR", 2.0, min=0.5)

atr = ta.atr(df, length)
plot(df.close - mult * atr, "Stop for a long", color="#22a67c")
plot(df.close + mult * atr, "Stop for a short", color="#F0566A")
