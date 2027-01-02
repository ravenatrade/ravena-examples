indicator("The second low", overlay=True)
L,H,C,O,V = [list(df[k]) for k in ['low','high','close','open','volume']]
n=len(C)
print('WINDOW',n,df.time.iloc[0],df.time.iloc[-1],df.time.diff().value_counts().to_dict())
floor=df.low.rolling(24).min().shift(1)
plot(floor,'Prior low',color='#20B997')
for a,b in [(24,int(n*.7)),(int(n*.7),n)]:
    groups=[[],[],[],[],[],[]]
    free=a
    for i in range(a,b-12):
        if i<free: continue
        s=min(L[i-24:i])
        if L[i]<s:
            k=0 if C[i]>s else 1
            free=i+12
        elif C[i]>max(H[i-24:i]):
            k=4
            free=i+12
        else: continue
        r=10000*(C[i+12]/O[i+1]-1)
        groups[k].append(r)
        if k==0: groups[2 if V[i]<sorted(V[i-24:i])[11]*.5+sorted(V[i-24:i])[12]*.5 else 3].append(r)
    groups[5]=[10000*(C[i+12]/O[i+1]-1) for i in range(a,b-12,12)]
    for j,x in enumerate(groups):
        if x: print('ROW',a,j,len(x),sum(z>10 for z in x),round(sum(x)/len(x),2),round(sum(z-10 for z in x)/len(x),2),round((sorted(x)[len(x)//2]+sorted(x)[(len(x)-1)//2])/2-10,2))
