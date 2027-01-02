indicator("Volume Profile III - Mirror test", overlay=True)
line = df.close * float('nan')
mirror = line.copy()
print(len(df),df.time.iloc[0],df.time.iloc[-1],df.time.diff().value_counts().to_dict())
for bins in [12,24,48]:
    scores = [[0]*6 for j in range(4)]
    for i in range(47,len(df)-13,12):
        w = df.iloc[i-47:i+1]
        low = min(w.low)
        step = (max(w.high)-low)/bins
        if step <= 0: continue
        v = [0.0]*bins
        for c,vol in zip(w.close,w.volume):
            v[min(bins-1,int((c-low)/step))] += vol
        poc = low+(v.index(max(v))+0.5)*step
        start = w.close.iloc[-1]
        other = 2*start-poc
        future = df.iloc[i+1:i+13]
        def hit(target):
            for j,(l,h) in enumerate(zip(future.low,future.high)):
                if l <= target <= h: return j
            return 12
        a,b = hit(poc),hit(other)
        if bins==24 and i==47: print(start,poc,other,a,b)
        outcome = 0 if a<b else 1 if b<a else 2 if a<12 else 3
        for group in [0,1 if i<len(df)*0.7 else 2,3 if low<=other<=max(w.high) else -1]:
            if group<0: continue
            scores[group][outcome]+=1
            scores[group][4]+=int(a<12)
            scores[group][5]+=int(b<12)
        if bins==24:
            line.iloc[i+1:i+13]=poc
            mirror.iloc[i+1:i+13]=other
    print(bins,scores)
plot(line,"POC",color="#20B997")
plot(mirror,"Mirror",color="#DE9353")
