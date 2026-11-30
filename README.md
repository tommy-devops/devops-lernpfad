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
- `git status` zeigt, wo eine Änderungen gerade steckt
- `git add` legt Änderugnen in den Staging-Bereich
- `git commit -m "..."` speichert einen Stand mit aussagekräftiger Nachricht

## Lektion 11: Erster Push zu GitHub
- `git push` überträgt lokale Commits ins GitHub-Repo (origin)
- Authentifizierung per Fine-grained Token statt Passwort
- Least Privilege: Token nur für dieses Repo, nur Contents, 30 Tage gültig

## Nächste Schritte
- [x] GitHub Repository erstellen
- [x] Git in der VM installieren
- [x] Erste Commits lokal erstellen
- [x] Ersten Push zu GitHub mit Fine-grained Token
- [ ] Linux-Grundlagen vertiefen: Rechte, Prozesse, Pakete
