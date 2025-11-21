n_db=int(input("Adjon meg egy darab számot: "))

paros=0
paratlan=0
osszeg=0

for i in range(n_db):
    n_szam=int(input("Kérek egy számot: "))
    if n_szam%2==0:
        paros+=1
    else:
        paratlan+=1
        osszeg=osszeg+n_szam        
print("A páros számok száma:", paros)
print("A páratlan számok száma:", paratlan)
print("A páratlan számok összege: ", osszeg)