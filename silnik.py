import random
def losuj_kod():
    tablica = []
    for i in range(4):
        liczba = random.randint(1, 100)
        tablica.append(liczba)
    return tablica