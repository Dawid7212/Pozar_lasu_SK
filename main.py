import random
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

spalone = 0
drzewo = 1
plonace = 2
woda = 3 # dodatkowy
kolory = ["black", "green", "orange", "lightblue"]
N = 20
P = 0.5

las = []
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
    i = random.randint(0, N)
    j = random.randint(0, N)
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
    return True

def czyDrzewoObokPlonie_moore (las, i, j):
    return True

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