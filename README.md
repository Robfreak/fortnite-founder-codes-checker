# Fortnite Founder Codes Checker

Automatisiertes Tool zum Abrufen von Fortnite Save the World (STW) Founder Codes.

Das Script übernimmt so viel wie möglich für dich.

## Installation

```bash
pip install -r requirements.txt
```

## Schnellstart (empfohlen)

Einfach starten – das Script öffnet den Browser für dich:

```bash
python check_codes.py
```

Dann:

1. Im Browser einloggen (falls nötig)
2. Den `authorizationCode` aus der JSON-Antwort **schnell** kopieren
3. Im Terminal einfügen und Enter drücken

Das Script prüft automatisch sowohl `epic` als auch `xbox` Codes.

## Weitere Optionen

```bash
# Code direkt mitgeben (wenn du ihn schon hast)
python check_codes.py --code DEIN_CODE

# Nur einen Typ prüfen
python check_codes.py --type epic
python check_codes.py --type xbox

# Browser nicht öffnen
python check_codes.py --no-browser
```

## Was das Script alles macht

- Öffnet die Auth-Seite automatisch im Browser
- Fragt interaktiv nach dem Code (mit optionaler Clipboard-Unterstützung)
- Tauscht den Code gegen Access Token + Account-ID
- Ruft die Friend-Codes-API ab (epic + xbox)
- Zeigt die Codes hübsch formatiert an
- Gibt klare Fehlermeldungen, wenn der Code abgelaufen ist

## Wichtige Hinweise

- Der Authorization Code ist nur **wenige Sekunden** gültig → nach dem Öffnen der Seite schnell sein
- Bei 2FA-Problemen: 2FA kurz deaktivieren, Vorgang durchführen, danach wieder aktivieren
- Das Tool speichert **keine** Passwörter und sendet nichts an Dritte
- Nur für den eigenen Account verwenden

## Disclaimer

Inoffizielles Tool. Epic kann die Endpunkte jederzeit ändern. Nutzung auf eigenes Risiko.

Basierend auf dem öffentlichen Guide und der Endpoint-Dokumentation von [LeleDerGrasshalmi/FortniteEndpointsDocumentation](https://github.com/LeleDerGrasshalmi/FortniteEndpointsDocumentation).
