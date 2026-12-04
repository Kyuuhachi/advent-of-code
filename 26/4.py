def W(s,t=1):
 while any(2<len({*s[d::t]+'?'})for d in range(t)):t+=1
 return t
print(sum(map(W,I:=open(0).read().split())),W(''.join(I)))
