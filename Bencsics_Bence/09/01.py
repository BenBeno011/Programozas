import random

tomb=[]

def szamok(x, y):
    for i in range(100):
        adatok=random.randint(x, y)
        tomb.append(adatok)
    return tomb

x=int(input("Kérek egy számot "))
y=int(input("Kérek egy számot "))

szamok(x, y)
print(tomb)