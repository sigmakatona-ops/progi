szam = 5

if szam > 10: # Elágazás
    print("Nagyobb 10-nél")
elif szam < 10: # Al elágazás (akkor végződik el ha az előző feltétel nem végződik el!)
    print("Kisebb 10-nél")
else: # Minden más esetben ez fut le
    print("Egyenlő 10-zel")

# Feladat
m= 160
sz = 200
if m < sz:
    print("Szabolcs egyértelműen magasabb mint a milán!")
elif m > sz:
    print("Milán tuti nem magasabb mint Szabolcs!")
else:
    print("Persze hogy egy magasak vagyunk!(Szabolcs a magasabb!)")

m=16
sz=16.004

if float(m) > sz:
    print("Milán biztos hogy nem idősebb!")
elif float(m) < sz:
    print("Nem volt kérdés hogy én idősebb vagyok!")
else:
    print("Akkor is én vagyok az idősebb")

szam = 0
if szam >= 0:
    print("Pozitív!")
elif szam < 0:
    print("Negatív!")
else:
    print("Folk 🥀💀")