indicator("Elliott wave oscillator", overlay=False)
# The difference of two averages, often used to find the strongest part of a move. Wave 3 is usually the peak.
fast = input("Fast", 5, min=2)
slow = input("Slow", 35, min=5)

mid = (df.high + df.low) / 2
osc = (ta.sma(mid, fast) / ta.sma(mid, slow) - 1) * 100
peak = osc.abs() == osc.abs().rolling(100).max()

plot(osc, "Oscillator in percent", color="#C99A54", style="columns")
hline(0)
marker(peak & ~peak.shift(1).fillna(False).astype(bool), "strongest", position="above", shape="circle")
