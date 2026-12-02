import shutil
from pathlib import Path
eingang = Path.home() / "autopilot" / "eingang"
archiv = Path.home() / "autopilot" / "archiv"
for datei in eingang.iterdir():
    print("Gefunden", datei.name)
    shutil.move(datei, archiv / datei.name)
