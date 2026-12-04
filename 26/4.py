def W(s,t=1):
 while any(len({*s[d::t]+'?'})>2 for d in range(t)):t+=1
 return t
print(sum(map(W,I:=open(0).read().split())),W(''.join(I)))
