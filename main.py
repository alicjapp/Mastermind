from silnik import losuj_kod
from ocena import ocen_ruch

tablica = losuj_kod()
proba_gracza = []
for i in range(4):
    liczba = int(input("Podaj liczbe od 1 do 100: "))
    proba_gracza.append(liczba)
trafienia = ocen_ruch(tablica, proba_gracza)
print(f"Liczba trafien gracza: {trafienia}")