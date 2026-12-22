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
        if x < 0.5:  #50% to drzwa
            wiersz.append(drzewo)
        elif x < 0.75:  #25% to spalone a reszta woda
            wiersz.append(spalone)
        else:
            wiersz.append(woda)
    las.append(wiersz)

#for wiersz in las:
#    print(wiersz)

legenda = [
    Patch(color="black", label="spalone"),
    Patch(color="green", label="drzewo"),
    Patch(color="orange",   label="płonie"),
    Patch(color="lightblue", label="woda"),
]
paletka = plt.matplotlib.colors.ListedColormap(kolory)
plt.imshow(las, cmap=paletka, vmin=0, vmax=3)
plt.legend(handles=legenda,loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=4)
plt.tight_layout()
plt.show()