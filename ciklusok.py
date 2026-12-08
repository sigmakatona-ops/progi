#Előtesztelő ciklus
# Bemenet -> Feltétel --Ha igaz--> Utasítások végrehajtása -> Vissza a feltételhez
#               |
#             Hamis
#               |    
#               V
#              Vége

# Valszeg le kell majd rajzolni

# 1 For
for i in range(0, 10):
    print(i)

# 2 While
i = 0
while(i< 10):
    print(i)
    i += 1 # Növelni kell manuálisan


# Gyakorlat
for i in range(10, 101):
    print(i)

for i in range(10, 101):
    if i % 3 == 0:
        print(i)

# Input + Ciklus

mettol = int(input("Mettől?: "))
meddig = int(input("Meddig?: "))
mivelosszunk = int(input("Melyik számmal legyenek oszthatók?: "))

for i in range(mettol, meddig + 1 ):
    if i % mivelosszunk == 0:
        print(i)


# Gondoltszám gyakorlat


# 1 Legegyszerűbb
gondoltszam = 67
tipp = int(input("Mi a tipp?: "))
if tipp == gondoltszam :
    print("Jól tippeltél bratyus!")
else:
    print("Rosszul tippeltél!")

# 2
gondoltszam = 67
tipp = int(input("Mi a tipp?: "))
if tipp == gondoltszam :
    print("Jól tippeltél bratyus!")
elif tipp > gondoltszam:
    print("Rosszul tippeltél!, Gondolj Kisebb számra")
elif tipp < gondoltszam:
    print("Rosszul tippeltél!, Gondolj Nagyobb számra")

#3 Ciklusos megoldás
gondoltszam = 67
elet = 3
tipp = str

while (gondoltszam != tipp and elet != 0): # Addig megy ameddig vagy a gondoltszám nem egyenlő a tippel vagy elfogy az élet
    tipp = int(input("Mi a tipp?: "))

    if tipp == gondoltszam:
        print("Jól tippeltél bratyus!")
    elif tipp > gondoltszam:
        print("Rosszul tippeltél!, Gondolj Kisebb számra")
        elet -= 1
        
    elif tipp < gondoltszam:
        print("Rosszul tippeltél!, Gondolj Nagyobb számra")
        elet -= 1
if elet == 0:
    print("Nem találtad ki! A gondolt szám:", gondoltszam)


