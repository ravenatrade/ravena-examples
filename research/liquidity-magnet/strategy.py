indicator("Liquidity magnet pilot", overlay=True)
H,L,C=[list(df[k]) for k in ['high','low','close']]
n=len(C)
print("INPUT",n,df.time.iloc[0],df.time.iloc[-1],df.time.diff().value_counts().to_dict())
if n<60 or df.time.diff().iloc[1:].nunique()!=1 or df.time.iloc[1]<=df.time.iloc[0]:
    raise ValueError("Check timestamps and history")
target=df.close*float('nan')
control=target.copy()
counts=[[0]*4 for _ in range(2)]
skip=[0]*3
for i in range(47,n-12,12):
    x=C[i]
    top=max(H[i-47:i+1])
    bot=min(L[i-47:i+1])
    u,v=top-x,x-bot
    if abs(u-v)<1e-10 or min(u,v)<=0:
        skip[0]+=1
        continue
    scale=sum(max(H[j],C[j-1])-min(L[j],C[j-1]) for j in range(i-13,i+1))/14
    if scale<=0 or not .5<=min(u,v)/scale<=2:
        skip[1]+=1
        continue
    y,S=(top,H) if u<v else (bot,L)
    near=[j for j in range(i-47,i+1) if abs(S[j]-y)<=.1*scale]
    if len(near)>1 and near[-1]-near[0]<6:
        skip[2]+=1
        continue
    z=2*x-y
    target.iloc[i+1:i+13]=y
    control.iloc[i+1:i+13]=z
    def hit(level):
        for j in range(1,13):
            if L[i+j]<=level<=H[i+j]: return j
        return 13
    a,b=hit(y),hit(z)
    k=0 if a<b else 1 if b<a else 2 if a<=12 else 3
    counts[int(len(near)>1)][k]+=1
print("SINGLE REPEATED SKIP",counts,skip)
plot(target,"Extreme",color="#18B79C")
plot(control,"Reflection",color="#E8A040")
