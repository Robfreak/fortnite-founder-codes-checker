# Fortnite Founder Codes Checker

Automatisiertes Tool zum Abrufen von Fortnite Save the World (STW) Founder Codes.

Es gibt **zwei Wege**: eine schöne Web-Oberfläche oder das klassische Terminal-Script.

---

## Web-Oberfläche (empfohlen)

Keine extra Dependencies nötig – nutzt nur die Python-Standardbibliothek.

```bash
python web_server.py
```

Dann im Browser öffnen: **http://localhost:8765**

1. Auf „Auth-Seite öffnen“ klicken
2. Bei Epic einloggen und den `authorizationCode` **schnell** kopieren
3. Code einfügen und auf „Codes abrufen“ klicken

Das wars. Die Seite prüft automatisch epic- und xbox-Codes.

---

## Terminal-Script

```bash
pip install -r requirements.txt   # nur einmal nötig
python check_codes.py
```

Das Script öffnet den Browser selbst und fragt interaktiv nach dem Code.

### Optionen

```bash
python check_codes.py --code DEIN_CODE
python check_codes.py --type epic
python check_codes.py --type xbox
python check_codes.py --no-browser
```

---

## Wichtige Hinweise

- Der Authorization Code ist nur **wenige Sekunden** gültig → nach dem Öffnen der Seite schnell sein
- Bei 2FA-Problemen: 2FA kurz deaktivieren, Vorgang durchführen, danach wieder aktivieren
- Das Tool speichert **keine** Passwörter und sendet nichts an Dritte
- Nur für den eigenen Account verwenden

## Disclaimer

Inoffizielles Tool. Epic kann die Endpunkte jederzeit ändern. Nutzung auf eigenes Risiko.

Basierend auf dem öffentlichen Guide und der Endpoint-Dokumentation von [LeleDerGrasshalmi/FortniteEndpointsDocumentation](https://github.com/LeleDerGrasshalmi/FortniteEndpointsDocumentation).
