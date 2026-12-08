I,B,C=open(0).read().split()[1::3]
g=lambda a:g((k:=int((8*(b:=int(a)-len(I))+8)**.5)-1>>1)*(k+5)//2-b)if a>=len(I)else I[a]
h=lambda t=1:''.join(g(P+int(B)-t)for P in range(int(C)))
print(h(),h(1-1e14))
