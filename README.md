# Fortnite Founder Codes Checker

Automatisiertes Tool zum Abrufen und Überprüfen von Fortnite Save the World (STW) Founder Codes über die Epic Games API.

Dieses Repository basiert auf dem öffentlichen HTTPie-Guide zum Abrufen von Founder Codes.

## Voraussetzungen

- Python 3.8+
- `requests` Bibliothek

```bash
pip install -r requirements.txt
```

## Verwendung

1. Gehe zu [Epic Games Login](https://epicgames.com) und logge dich ein.
2. Besuche diesen Link, um einen Authorization Code zu erhalten:

   ```
   https://www.epicgames.com/id/api/redirect?clientId=ec684b8c687f479eadea3cb2ad83f5c6&responseType=code
   ```

3. Kopiere den `authorizationCode` Wert aus der JSON-Antwort (er läuft nach wenigen Sekunden ab – sei schnell!).

4. Führe das Script aus:

```bash
python check_codes.py --code DEIN_AUTHORIZATION_CODE
```

Optional kannst du den Code-Typ angeben (`epic` oder `xbox`):

```bash
python check_codes.py --code DEIN_CODE --type xbox
```

## Was das Script macht

1. Tauscht den Authorization Code gegen einen Access Token (mit dem öffentlichen Fortnite PC Client).
2. Ruft die Friend Codes API ab.
3. Zeigt vorhandene Codes an (falls vorhanden).

## Wichtige Hinweise

- Der Authorization Code ist nur wenige Sekunden gültig. Lade die Redirect-Seite ggf. neu und kopiere schnell.
- 2FA kann Probleme verursachen – deaktiviere sie ggf. temporär während des Prozesses.
- Dieses Tool speichert keine Credentials und sendet nichts an Dritte.
- Nur für den eigenen Account verwenden.
- Die Client-Credentials sind die öffentlichen des Fortnite PC Clients und ändern sich selten.

## Disclaimer

Dies ist ein inoffizielles Tool. Epic Games kann die Endpunkte jederzeit ändern. Nutzung auf eigenes Risiko. Keine Haftung für Account-Probleme oder gesperrte Codes.

Basierend auf dem öffentlichen Guide und der Endpoint-Dokumentation von [LeleDerGrasshalmi/FortniteEndpointsDocumentation](https://github.com/LeleDerGrasshalmi/FortniteEndpointsDocumentation).
