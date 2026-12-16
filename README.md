# DevOps-Lernpfad

Mein Setup: Windows-Laptop, VirtualBox, Ubuntu 25.04

Mein Ziel: Wissen und lernen was einen DevOps- und Cloud Engineer ausmacht und wie man es wird.

## Was ich gelernt habe

## Lektion 1 - 6
- Meinen ersten Snapshot erstellt in der VM
- Terminal-Befehle gelernt wie: `cd`, `pwd`, `ls`, `cp`, `rm -i`, `touch`, `echo`, `cat`, `nano`, `mv`, `mkdir`, `rmdir` .
- Erfahren was Git und GitHub ist und wie die Unterschiede liegen

## Lektion 7: GitHub Portfolio
- GitHub Account `tommy-devops` angelegt
- Öffentliches Repository `devops-lernpfad` erstellt
- README mit Markdown geschrieben (Überschriften, Listen, Backticks, Checklisten)

## Lektion 8: Software installieren und Konto absichern
- Mit `sudo` Befehle als Administrator ausgeführt
- Paketliste mit `sudo apt update` aktualisiert
- Git 2.53.0 mit `sudo apt install git` installiert
- Vorher Snapshot `02-vor-git` als Sicherheitspunkt angelegt
- Zwei-Faktor-Authentifizierung (2FA) für GitHub aktiviert

## Lektion 9: Git einrichten und Repository klonen
- Name und E-Mail mit `git config --global` hinterlegt (noreply-Adresse für Datenschutz)
- Versteckte Dateien mit `ls -a` angezeigt, z. B. `~/.gitconfig`
- Repository mit `git clone` auf die VM geholt
- Bisherige Commits mit `git log` angesehen

## Lektion 10: Änderungen versionieren
- `git status` zeigt, wo eine Änderung gerade steckt
- `git add` legt Änderungen in den Staging-Bereich
- `git commit -m "..."` speichert einen Stand mit aussagekräftiger Nachricht

## Lektion 11: Erster Push zu GitHub
- `git push` überträgt lokale Commits ins GitHub-Repo (origin)
- Authentifizierung per Fine-grained Token statt Passwort
- Least Privilege: Token nur für dieses Repo, nur Contents, 30 Tage gültig

## Lektion 12: Dateirechte
- Rechte mit ls -l lesen: Typ (d/-) und 3 Kästchen (Besitzer, Gruppe, Andere)
- `chmod` mit Buchstaben (u+x) und Zahlen (r=4, w=2, x=1, z. B. 750, 640)
- Bei Ordnern heißt x: durch die Tür gehen dürfen

## Lektion 13: Benutzer und Gruppen
- `adduser` legt Benutzer an, `groupadd` legt Gruppen an
- `usermod -aG gruppe user`: Benutzer in Gruppen aufnehmen (-a = dazu, nicht ersetzen)
- `chown besitzer:gruppe`: Besitz eines Ordners ändern (z. B. /srv/buchhaltung) 

## Lektion 14: Prozesse
- `ps / ps aux` zeigt laufende Programme, jedes mit eigener PID
- `top` zeigt live, wer wie viel CPU und RAM verbraucht
- `sleep 300 &` startet im Hintergrund, `kill PID` beendet einen Prozess
- `PID 1` = systemd, der Chef aller Prozesse

## Lektion 15: Dienste mit systemd
- `systemctl status / start / stop` zeigt, startet und stoppt einen Dienst (z. B. cron)
- `systemctl enable / disable` legt fest, ob er beim Hochfahren automatisch startet
- `stop` ist nicht dasselbe wie `disable`: stop = jetzt aus, disable = beim nächsten Start aus

## Lektion 16: Automatisierung mit cron und Python
- `crontab -e` öffnet den Terminkalender, `crontab -l` zeigt ihn an
- 5 Zeitfelder: Minute, Stunde, Tag, Monat, Wochentag (`*` = jede)
- `#` vor einer Zeile = auskommentiert (Schalter aus)
- Projekt `sortieren.py`: verschiebt jede Minute alle Dateien von `eingang` nach `archiv`
- `python3 datei.py` braucht kein x-Recht, weil python3 die Datei nur liest

## Lektion 17: Überschreibschutz V2
- `while`-Schleife: wiederholt, solange die Frage mit Ja beantwortet wird
- `sicherer_name()` sucht den ersten freien Namen: `foto.jpg`, `foto_2.jpg`, `foto_3.jpg` ...
- Live getestet: keine Datei im Archiv wird mehr überschrieben
- Git-Workflow: `git status`, `git diff`, `git add`, `git commit`, `git push`

## Lektion 18: Sicherheitsnetz mit try/except
- `try:` versucht eine Aktion, `except PermissionError:` fängt den Fehler auf
- Der Sortierer überspringt gesperrte Dateien und macht mit den anderen weiter
- Live getestet: Archiv mit `chmod 555` gesperrt, danach mit `chmod 755` wieder freigegeben

## Lektion 19: Logging, der Sortierer führt Tagebuch
- `logging.basicConfig` richtet die Log-Datei mit Zeitstempel ein
- `logging.info` für normale Meldungen, `logging.warning` für Probleme
- Live getestet: gesperrtes Archiv erzeugt WARNING, cron-Läufe sind im Log jede Minute sichtbar

## Lektion 20: venv, pip und das erste PDF lesen
- `python3 -m venv` baut eine eigene Werkzeugkiste, `source .../activate` öffnet sie, `deactivate` schließt sie
- `pip install pypdf` holt ein Paket nur in die Kiste ohne `sudo`
- `pdf_lesen.py` liest den Text einer Test-Rechnung aus
- Ohne Kiste: `ModuleNotFoundError`. Mit vollem Pfad zum Kisten-Python läuft es auch ohne Aktivieren (wichtig für cron)

## Lektion 21: Der Autopilot liest PDF-Rechnungen
- cron startet `sortieren.py` jetzt mit dem Python aus der venv (voller Pfad)
- `from pypdf import PdfReader` holt die Lesebrille in den Roboter
- Weiche `if datei.suffix == ".pdf":` liest nur PDFs und schreibt den Text ins Log
- `=` gibt einen Namen, `==` vergleicht

## Lektion 22: Der Autopilot fischt den Betrag heraus
- `text.splitlines()` zerschneidet den PDF-Text in Zeilen (Streifen)
- `zeile.startswith("Betrag")` findet nur Zeilen, die mit Betrag anfangen
- `zeile.split()[1]` nimmt das Wort an Platz 1 (Python zählt ab 0)
- Ergebnis im Log: `INFO Betrag: 49,00` 
- Einrückung 8/12/16: die Schleife steckt in PDF-Weiche

## Lektion 23: Der Autopilot benennt Rechnungen nach Betrag um
- `zielname = datei.name` legt für jede Datei einen Namens-Zettel an
- Bei einem Betrag wird er überschrieben: `"rechnung_" + Betrag + ".pdf"`
- `shutil.move` legt die Datei unter `zielname` ab, der Überschreibschutz bleibt
- Ergebnis im Archiv: `rechnung_49,00.pdf`

## Lektion 24: Netzwerk-Grundlagen und Fehlersuche
- `ip a` zeigt die IP-Adresse (Hausnummer): `lo` = 127.0.0.1, `enp0s3` = 10.0.2.15/24
- `/24` = die ersten 3 Zahlen sind das Netz (Straße)
- `ip r` zeigt das Gateway (`default via 10.0.2.2`), per DHCP zugeteilt
- `ping -c 4` prüft, ob ein Ziel antwortet (ICMP, Zeit in ms, ttl)
- Fehlersuche in 3 Schritten: Gateway -> `1.1.1.1` (Internet) -> `github.com` (DNS)
- Private IPs (10.x, 172.16-31.x, 192.168.x) sind aus dem Internet nicht erreichbar

## Lektion 25: SSH - Fernzugang mit Schlüssel
- `sudo apt install openssh-server` installiert den SSH-Server (Tür 22)
- `ssh.socket` weckt den Dienst erst beim ersten Anruf (inactive -> active (running))
- `ssh student@localhost` meldet sich an, `exit` legt auf
- `ssh-keygen -t ed25519` erzeugt ein Schlüsselpaar: `.pub` = Schloss (öffentlich), ohne `.pub` = Schlüssel (geheim!)
- `ssh-copy-id` hängt das Schloss an den Server, danach Anmeldung ohne Passwort

## Lektion 26: Firewall mit UFW
- `sudo ufw status` zeigt, ob der Pförtner im Dienst ist
- `sudo ufw allow ssh` erlaubt Tür 22 (TCP), erst erlauben, dann einschalten!
- `sudo ufw enable` schaltet die Firewall ein (auch nach Neustart)
- Ports sind weltweite Absprachen: 22 SSH, 80 HTTP, 443 HTTPS, 993 IMAPS
- Alles, was nicht erlaubt ist, wird abgewiesen

## Lektion 27: Backups mit tar und cron
- Snapshot = Foto der ganzen VM, Backup = Kopie wichtiger Daten an einem anderen Ort
- 3-2-1-Regel: 3 Kopien, 2 Speicherorte, 1 außer Haus
- `tar -czf ziel.tar.gz ordner` packt ein Archiv (c = packen, z = komprimieren, f = Dateiname)
- `tar -tzf` zeigt den Inhalt, `tar -xzf ... -C ordner` packt dort aus (Restore-Test)
- `rm -r` löscht einen Ordner mit Inhalt (ohne Papierkorb!)
- cron `0 2 * * *` erstellt jede Nacht um 2 Uhr automatisch ein Backup

## Lektion 28: Docker-Grundlagen
- Image = Rezept (Bauplan), Container = fertige Lunchbox (laufendes Programm)
- `sudo apt install docker.io` installiert Docker als Dienst
- `docker run hello-world` holt das Image vom Docker Hub (pull) und startet einen Container
- `docker images` zeigt Images, `docker ps -a` zeigt alle Container
- `docker rm NAME` löscht einen Container, das Image bleibt
- Exit-Code (0) = Erfolg, jede andere Zahl = Fehler
- `usermod -aG docker student` + neu anmelden = Docker ohne sudo (Achtung: fast admin-Rechte)

## Lektion 29: Eigenes Dockerfile
- Dockerfile = Rezeptkarte, heißt genau so (großes D, ohne Endung)
- `FROM` = Grundlage (z. B. python:3.12-slim), `COPY` = Datei in die Box, `CMD` = Startbefehl
- `docker build -t name .`, baut ein Image aus dem Dockerfile im aktuellen Ordner
- `docker run --rm name` startet einen Container und räumt ihn danach automatisch weg
- Dateien sind ins Image eingebacken: nach Änderungen neu bauen
- Images bestehen aus Schichten, die Grundlage wird nicht doppelt gespeichert

## Lektion 30: Autopilot im Docker-Container
- Bild Restaurantküche: VM = Speisesaal, Container = Küche, Volume = Durchreiche
- Dockerfile: `FROM`, `COPY requirements.txt`, `RUN pip install -r`, `COPY sortieren.py`, `CMD`
- `RUN` läuft einmal beim Bauen, `CMD` bei jedem Start
- `docker run --rm -v /home/student/autopilot:/home/student/autopilot -e HOME=/home/student autopilot`
- `-v` = Ordner der VM erscheint in der Box, `-e HOME` = Box sucht nicht in /root
- `Unterminated quoted string` = Anführungszeichen nicht geschlossen
- Ergebnis: Rechnung aus eingang als `rechnung_49,00_2.pdf` im Archiv

## Lektion 31: .dockerignore
- Bild Umzugskarton: `.dockerignore` = Zettel "bitte nicht einpacken"
- Inhalt: `venv` (die Box hat eigene Werkzeuge)
- Punkt am Anfang = versteckte Datei, nur `ls -a` zeigt sie
- Build-Kontext danach nur 55,81 KB

## Lektion 32: Docker Compose
- Bild Dienstplan an der Küchenwand: einmal aufschreiben, dann kurz starten
- Installation: `sudo apt install docker-compose-v2`
- `compose.yaml`: `services`. `build: .`, `volumes`, `environment`
- YAML: Einrückung mit Leerzeichen, gleiche Stufe = gleich weit
- Start: `docker compose run --rm autopilot`
- Image heißt automatisch `autopilot-autopilot` (Ordner-Koch)
- DNS-Fehler beim Build (`name resolution`) -> VM neu starten
- Ergebnis: `rechnung_49,00_3.pdf` im Archiv

## Nächste Schritte
- [x] GitHub Repository erstellen
- [x] Git in der VM installieren
- [x] Erste Commits lokal erstellen
- [x] Ersten Push zu GitHub mit Fine-grained Token
- [x] Linux-Grundlagen vertiefen: Rechte, Prozesse, Pakete
- [x] Logging: Sortierer schreibt ein Protokoll
- [x] Python venv & pip
- [x] PDF lesen im Autopiloten
- [x] Betrag aus PDF-Rechnungen lesen
- [x] Rechnungen automatisch nach Betrag umbenennen
- [x] Netzwerk-Grundlagen: ip, ping, Gateway, DNS
- [x] SSH-Zugang mit Schlüssel einrichten
- [ ] SSH absichern (Passwort-Login abschalten)
- [x] Firewall mit UFW
- [x] Backup-Strategie
- [x] Docker installieren und erste Container
- [x] Eigenes Docker-Image für den Autopiloten
