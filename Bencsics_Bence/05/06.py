szoveg=str(input("Kérek egy mondatot: "))
hossz=len(szoveg)
kiirando
for i in range(0, mondat):
    if szoveg[i]!="<" and szoveg[i]!=">":
        print(szoveg[i], end="")
print("")
    else:
        print("A mondatban nincs <>.")