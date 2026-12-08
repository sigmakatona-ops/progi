#(Claude által generált!)

# input() - Bekér valamit a felhasználótól
nev = input("Mi a neved? ")
print("Szia", nev)

# Az input() MINDIG stringet (szöveget) ad vissza!
a = input("Első szám: ")
b = input("Második szám: ")
print(a + b)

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