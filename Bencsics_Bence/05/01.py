mondat=str(input("Kérek egy mondatot: "))

hossz=len(mondat)

szokozok_szama=0

for i in range(0, hossz):
    if mondat[i]==" ":
        szokozok_szama+=1

print("A mondatban található szóközök száma:", szokozok_szama)