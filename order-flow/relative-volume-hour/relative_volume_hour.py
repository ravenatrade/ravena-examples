indicator("Volume for this hour of the day", overlay=False)
# Volume at 14:00 is compared with earlier days at 14:00, not with the quiet night before.
days = input("Days to compare", 20, min=5)

hour = (df.time // 3600) % 24
usual = df.volume.groupby(hour).transform(lambda v: v.shift(1).rolling(days, min_periods=5).mean())
ratio = df.volume / usual

plot(ratio, "Times normal for this hour", color="#C99A54", style="columns")
hline(1, "Normal")
hline(2, "Twice the usual")
