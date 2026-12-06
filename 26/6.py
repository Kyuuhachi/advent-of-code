M={}
for i in open(0).read().split():
 a,B=i.split("-")
 for b in B.split(","):
  M.setdefault(a,set()).add(b)
  M.setdefault(b,set()).add(a)

S={*M}
while len(S)>1:
 S={k for k in S if len(S&M[k])>2}
print(*S)

corners = {k for k in M if len(M[k])==2}
for K in corners:
 d={}
 q=[(K,0)]
 for k,x in q:
  if k not in d:
   d[k]=x
   q+=[(v,x+1)for v in M[k]]
 a,b=d["3"]-d["1"],d["2026"]-d["1"]
 if a==-4:P=b
 if a==14:Q=b
print((94+Q-P)//2,(60+Q+P)//2)
