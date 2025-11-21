t=int(input("Kérek egy évszámot (1800 és 2099 között): "))

if 1800<=t<=2099:
    a=t%19
    b=t%4
    c=t%7
    d=(19*a+24)%30
    e=(2*b+4*c+6*d+5)%7
else:
    print("Nem megfelelő az évszám.")
h=22+d+e
if e==6 and d==29:
    h=50
    if h<=31:
        print("Március", h, ". lesz Húsvét.")
    else:
        print("Április", h-31, ". lesz Húsvét.")
else:
    if h<=31:
        print("Március", h, ". lesz Húsvét.")
    else:
        print("Április", h-31, ". lesz Húsvét.")
if e==6 and d==28 and a>10:
    h=49
    if h<=31:
        print("Március", h, ". lesz Húsvét.")
    else:
        print("Április", h-31, ". lesz Húsvét.")
