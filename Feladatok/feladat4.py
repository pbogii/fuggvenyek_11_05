#Írj egy programot, amely a felhasználótól bekér 3 szót, ezeket egy listában tárolja, és egy eljárás segítségével meghatározza,
#  és a képernyőre kiírja, melyik a legrövidebb szó!

def legrov(szavak):
    print("A legrövidebb szó:", max(szavak, key=len) )

szavak = []
szavak.append(input("Adj meg egy szót"))
szavak.append(input("Meg még egyet"))
szavak.append(input("Meg még egyet"))

legrov(szavak)
