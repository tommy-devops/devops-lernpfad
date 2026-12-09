import shutil
from pathlib import Path
import logging
from pypdf import PdfReader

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
    zielname = datei.name
    if datei.suffix == ".pdf":
        text = PdfReader(datei).pages[0].extract_text()
        logging.info("Inhalt: " + text)
        for zeile in text.splitlines():
            if zeile.startswith("Betrag"):
                logging.info("Betrag: " +  zeile.split()[1])
                zielname = "rechnung_" + zeile.split()[1] + ".pdf"
    try:
        shutil.move(datei, sicherer_name(archiv / zielname))
    except PermissionError:
        logging.warning("Keine Berechtigung, übersprungen: " +  datei.name)
