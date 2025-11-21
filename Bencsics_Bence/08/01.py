n=10
a=1
tomb=[]

for i in range(n):
    sor=[]
    for j in range(n):
        sor.append(a)
        a+=1
    tomb.append(sor)

for sor in tomb:
    print(' '.join(str(x) for x in sor))