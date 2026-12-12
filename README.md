# Fortnite Founder Codes Checker

Automatisiertes Tool zum Abrufen von Fortnite Save the World (STW) Founder Codes.

## Web-Version (GitHub Pages + Actions)

Die Seite wird automatisch per GitHub Actions deployed.

**Live:** https://robfreak.github.io/fortnite-founder-codes-checker/

### Pages-Quelle umstellen (einmalig)

1. Repository → **Settings** → **Pages**
2. Source auf **GitHub Actions** stellen (nicht mehr "Deploy from a branch")
3. Speichern

Danach wird bei jedem Push auf `main` automatisch deployed.

> **Hinweis:** Wegen CORS-Beschränkungen von Epic funktioniert der direkte API-Aufruf im Browser oft nicht. Die Seite zeigt dann fertige `curl`-Befehle und verweist auf die lokale Version.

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
