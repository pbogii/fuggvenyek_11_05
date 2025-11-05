#Alakítsd át az előző programot úgy, hogy a felhasználó adhassa meg
#  a koordinátákat, ahová a program 'O' helyett '+' jelet ír. 
# A koordináták bekérése és a mező kirajzolása addig ismétlődjön,
#  amíg a felhasználó negatív számot nem ad meg koordinátaként!

def mezot_rajzol(sor_index, oszlop_index):
    for sor in range(3):
        for oszlop in range(6):
            if sor == sor_index and oszlop == oszlop_index:
                print('+ ', end='')
            else:
                print('O ', end='')
        print()
sorx = int(input("Adj meg egy számot 0, 1, 2 közül"))
oszlopy = int(input("Adj meg egy számot 0, 1, 2, 3, 4, 5 közül"))
mezot_rajzol(sorx , oszlopy)

