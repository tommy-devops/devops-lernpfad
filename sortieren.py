import shutil
from pathlib import Path
eingang = Path.home() / "autopilot" / "eingang"
archiv = Path.home() / "autopilot" / "archiv"

def sicherer_name(ziel):
    neu = ziel
    nummer = 2
    while neu.exists():
        neu = ziel.parent / (ziel.stem + "_" + str(nummer) + ziel.suffix)
        nummer = nummer + 1
    return neu

for datei in eingang.iterdir():
    print("Gefunden", datei.name)
    shutil.move(datei, sicherer_name(archiv / datei.name))
