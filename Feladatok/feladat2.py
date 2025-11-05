# Írj eljárást, amely paraméterül kapott számról eldönti, és a képernyőre kiírja, hogy negatív, pozitív vagy nulla-e!

def szam(milyen):
    if milyen >= 0 :
        print("Ez a szám pozitív!")
    else:
        print("Ez a szám negatív!")

milyen = int(input("Adj meg egy számot!"))
szam(milyen)