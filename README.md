# Fortnite Founder Codes Checker

Automatisiertes Tool zum Abrufen von Fortnite Save the World (STW) Founder Codes.

## Web-Version (GitHub Pages)

Sobald GitHub Pages aktiviert ist, erreichst du die Seite unter:

**https://robfreak.github.io/fortnite-founder-codes-checker/**

### Pages aktivieren (einmalig)

1. Gehe ins Repository → **Settings** → **Pages**
2. Unter **Source** wähle **Deploy from a branch**
3. Branch: `main`
4. Folder: `/docs`
5. Speichern

Nach 1–2 Minuten ist die Seite live.

> **Hinweis:** Wegen CORS-Beschränkungen von Epic funktioniert der direkte API-Aufruf im Browser oft nicht. Die Seite zeigt dann fertige `curl`-Befehle und den Link zur lokalen Version an.

---

## Lokale Web-Oberfläche (empfohlen – funktioniert immer)

```bash
python web_server.py
```

Dann öffnen: **http://localhost:8765**

Hier gibt es keine CORS-Probleme, weil der kleine Python-Server als Proxy dient.

---

## Terminal-Script

```bash
pip install -r requirements.txt
python check_codes.py
```

---

## Wichtige Hinweise

- Der Authorization Code ist nur **wenige Sekunden** gültig
- Bei 2FA-Problemen: 2FA kurz deaktivieren, Vorgang durchführen, danach wieder aktivieren
- Das Tool speichert **keine** Passwörter
- Nur für den eigenen Account verwenden

## Disclaimer

Inoffizielles Tool. Epic kann die Endpunkte jederzeit ändern. Nutzung auf eigenes Risiko.
