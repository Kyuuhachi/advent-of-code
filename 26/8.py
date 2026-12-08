I,B,C=open(0).read().split()[1::3]
g=lambda a:I[a:a+1]or g((k:=int((8*(b:=a-len(I))+8)**.5)-1>>1)*(k+5)//2-b)
h=lambda t=1:''.join(g(P+int(B)-int(t))for P in range(int(C)))
print(h(),h(1-1e14))
