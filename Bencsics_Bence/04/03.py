n_szam=int(input("Kérek egy természetes számot: "))
for i in range(n_szam):
    for j in range(n_szam):
        print("XO", end="")
    print("")
    for j in range(n_szam):
        print("OX", end="")
    print("")