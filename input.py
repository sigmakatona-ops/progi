#(Claude által generált!)

# input() - Bekér valamit a felhasználótól
nev = input("Mi a neved? ")
print("Szia", nev)

# Az input() MINDIG stringet (szöveget) ad vissza!
a = input("Első szám: ")   # pl. 5
b = input("Második szám: ")   # pl. 3
print(a + b)   # 53 (egymás mellé írja a két szöveget)

# Átalakítás
# int()   - Egész számmá
# float() - Nem egész számmá
a = int(input("Első szám: "))
b = int(input("Második szám: "))
print(a + b)   # 8

# Feladat
milan = float(input("Milyen magas Milán? "))
szabolcs = float(input("Milyen magas Szabolcs? "))

if milan < szabolcs:
    print("Szabolcs a magasabb!")
elif milan > szabolcs:
    print("Milán a magasabb!")
else:
    print("Egyforma magasak!")