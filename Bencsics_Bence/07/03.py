lista=[]
szam=int(input("Kérek egy számot: "))
while szam>0:
    lista.append(szam)
    szam=int(input("Kérek egy számot: "))

for i in range(len(lista)):
    print(lista[i])

print("")

a=0

for i in range(len(lista)):
    a-=1
    print(lista[a])

mini=0
maxi=0

for i in range(len(lista)):
    if lista[i] > maxi:
        maxi=i

for i in range(len(lista)):
    if lista[i] < lista[mini]:
        mini=i

print("")


print(min(lista), "index:", mini)
print(max(lista), "index:", maxi)