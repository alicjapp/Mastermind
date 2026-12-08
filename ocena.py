trafienia = 0
for i in range(4):
    proba_gracza = int(input("Podaj liczbe od 1 do 100: "))
    if proba_gracza in tablica:
        trafienia += 1
print(f"Liczba trafien gracza: {trafienia}")
