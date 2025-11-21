mondat=str(input("Kérek egy mondatot: "))

hossz=len(mondat)

for i in range(0, hossz):
    if mondat[i]!=" ":
        print(mondat[i], end="")