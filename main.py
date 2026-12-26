import random
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import time

spalone = 0
drzewo = 1
plonace = 2
woda = 3 # dodatkowy
kolory = ["black", "green", "orange", "lightblue"]
N = 20
P = 0.5
las = []

def generujLas():
    for i in range(N):
        wiersz = []
        for j in range(N):
            x = random.random()
            if x < 0.6:  #60% to drzwa
                wiersz.append(drzewo)
            elif x < 0.85:  #25% to spalone a reszta woda
                wiersz.append(spalone)
            else:
                wiersz.append(woda)
        las.append(wiersz)

    while True:
        i = random.randint(0, N-1)
        j = random.randint(0, N-1)
        if las[i][j] == drzewo:
            las[i][j] = plonace
            break


#for wiersz in las:
#    print(wiersz)

legenda = [
    Patch(color="black", label="spalone"),
    Patch(color="green", label="drzewo"),
    Patch(color="orange",   label="płonie"),
    Patch(color="lightblue", label="woda"),
]
paletka = plt.matplotlib.colors.ListedColormap(kolory)

def wyswietlLas (las, iteracja):
    plt.clf()
    plt.imshow(las, cmap=paletka, vmin=0, vmax=3)
    plt.title(f"Iteracja nr: {iteracja}")
    plt.legend(handles=legenda,loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=4)
    plt.tight_layout()
    plt.show()

def czyDrzewoObokPlonie_neumann (las, i, j):
    mozliwePozyI = [-1, 0, 1]
    mozliwePozyJ = [-1, 0, 1]
    for ii in mozliwePozyI:
        for jj in mozliwePozyJ:
            if(ii == 0 and jj == 0):
                continue
            if (ii == 1 and jj == 1):
                continue
            if (ii == -1 and jj == -1):
                continue
            if (ii == -1 and jj == 1):
                continue
            if (ii ==  1 and jj == -1):
                continue
            pozSasiadI = i + ii
            pozSasiadJ = j + jj
            if pozSasiadI > 0 and pozSasiadI < len(las) and pozSasiadJ > 0 and pozSasiadJ > len(las[0]):
                if(las[pozSasiadI][pozSasiadJ] == plonace):
                    return True
    return False

def czyDrzewoObokPlonie_moore (las, i, j):
    mozliwePozyI = [-1, 0, 1]
    mozliwePozyJ = [-1, 0, 1]
    for ii in mozliwePozyI:
        for jj in mozliwePozyJ:
            if(ii == 0 and jj == 0):
                continue
            pozSasiadI = i + ii
            pozSasiadJ = j + jj
            if pozSasiadI > 0 and pozSasiadI < len(las) and pozSasiadJ > 0 and pozSasiadJ > len(las[0]):
                if(las[pozSasiadI][pozSasiadJ] == plonace):
                    return True

    return False

generujLas()
liczbaIteracji = 0
czyKontynuowac = True
while czyKontynuowac:
    liczbaPlononcych = 0
    nowyLas = []
    for wiersz in las:
        nowyLas.append(wiersz[:])
    for i in range(N):
        for j in range(N):
            if las[i][j] == drzewo:
                if random.random() < P and czyDrzewoObokPlonie_moore(las, i , j):
                    nowyLas[i][j] = plonace
            elif las[i][j] == plonace:
                nowyLas[i][j] = spalone
    las = nowyLas
    liczbaIteracji += 1
    wyswietlLas(las, liczbaIteracji)
    time.sleep(0.4)

    for i in las:
        if plonace in i:
            liczbaPlononcych += 1
    if liczbaPlononcych == 0:
        czyKontynuowac = False
plt.show()