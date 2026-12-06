import shutil
from pathlib import Path
import logging

logging.basicConfig(filename="/home/student/autopilot/sortieren.log", level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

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
    logging.info("Gefunden: " +  datei.name)
    try:
        shutil.move(datei, sicherer_name(archiv / datei.name))
    except PermissionError:
        logging.warning("Keine Berechtigung, übersprungen: " +  datei.name)
