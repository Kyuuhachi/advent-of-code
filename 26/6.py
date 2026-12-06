M={}
G=M.setdefault
for i in open(0).read().split():
 a,B=i.split("-")
 for b in B.split(","):G(a,{a}).add(b);G(b,{b}).add(a)
S={*M}
for K in M:
 S={k for k in S if len(S&M[k])in{1,4,5}}
 d=[{},M][len(M[K])!=3];q=[(K,0)]
 for k,x in q:
  if k not in d:d[k]=x;q+=[(v,x+1)for v in M[k]]
 a,b=d["3"]-d["1"],d["2026"]-d["1"];a!=-4 or(P:=b);a!=14 or(Q:=b)
print(*S,47+(Q-P)//2,30+(Q+P)//2)
