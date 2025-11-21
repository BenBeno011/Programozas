elsoidopont_ora=int(input("Adja meg az első időpont óráját: "))
elsoidopont_perc=int(input("Adja meg az első időpont percét: "))
elsoidopont_ms=int(input("Adja meg az első időpont másodpercét: "))

masodikidopont_ora=int(input("Adja meg az első időpont óráját: "))
masodikidopont_perc=int(input("Adja meg az első időpont percét: "))
masodikidopont_ms=int(input("Adja meg az első időpont másodpercét: "))

elso_ora_ms=elsoidopont_ora*60*60
elso_perc_ms=elsoidopont_perc*60
elso_ossz=elso_ora_ms+elso_perc_ms+elsoidopont_ms

masodik_ora_ms=masodikidopont_ora*60*60
masodik_perc_ms=masodikidopont_perc*60
masodik_ossz=masodik_ora_ms+masodik_perc_ms+masodikidopont_ms

ossz=masodik_ossz-elso_ossz

print("A két időpont között", ossz, "másodperc telt el.")