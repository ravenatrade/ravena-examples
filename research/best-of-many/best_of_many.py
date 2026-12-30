indicator("The best of many useless strategies", overlay=False)
# Every strategy here buys and sells at random moments. None of them knows anything.
# The line shows the profit of the best one, the second line the average of all.
tries = input("Strategies to try", 20, min=1, max=200)
hold = input("Candles in each trade", 10, min=1)
seed = input("Start number", 1, min=1)

rng = np.random.default_rng(int(seed))
step = df.close.pct_change().fillna(0).values
n = len(step)
sums = []
for _ in range(int(tries)):
    starts = np.repeat(rng.random(n // int(hold) + 1) < 0.5, int(hold))[:n]
    sums.append(np.cumsum(np.where(starts, step, 0)) * 100)
all_ = np.array(sums)
best = all_[np.argmax(all_[:, -1])]

plot(pd.Series(best, index=df.index), "Best of all, percent", color="#C99A54", width=2)
plot(pd.Series(all_.mean(axis=0), index=df.index), "Average of all, percent", color="#8b8f98")
hline(0)
