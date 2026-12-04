*I,=open("4.in").read().splitlines()
def W(s,t=0):
	while True:
		t+=1
		if all(len(set(s[d::t])-{'?'})<2 for d in range(t)):return t
print(sum(map(W,I)),W(''.join(I)))
