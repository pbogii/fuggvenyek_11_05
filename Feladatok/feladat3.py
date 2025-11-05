#Írj eljárást, amely paraméterül kapott 2 számot összehasonlít, és a képernyőre kiírja, melyik a nagyobb szám! Kezeld azt az esetet is, ha a két szám egyenlő!

def viszonyitas(x , y):
    if x > y:
        print(f"{x} nagyobb mint {y}")
    elif x < y:
        print(f"{x} kisebb mint {y}")
    else:
        print(f"{x} egyenlő {y}")

x = int(input("Adj meg egy számot"))
y = int(input("Adj meg mégegyet"))

viszonyitas(x , y)