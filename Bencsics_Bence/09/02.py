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

def resz(a, b):
    minindex=-1
    for i in range(a, b):
        if tomb[i] < tomb[minindex]:
            minindex=i
    return minindex

a=int(input("Kérek egy számot "))
b=int(input("Kérek egy számot "))

fgfhg = resz(a,b)

print(fgfhg)