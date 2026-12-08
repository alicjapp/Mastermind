def ocen_ruch(tablica, proba_gracza):
    trafienia = 0
    for i in range(4):
        if proba_gracza[i] == tablica[i]:
            trafienia += 1
    return trafienia