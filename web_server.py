#!/usr/bin/env python3
"""
Einfacher lokaler Webserver für den Fortnite Founder Codes Checker.
Dient die Web-UI und proxyt die Epic-API-Aufrufe (löst CORS-Probleme).

Starten mit:
    python web_server.py

Dann im Browser http://localhost:8765 öffnen.
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import urllib.request
import urllib.error
import base64
import os
import sys
from pathlib import Path

PORT = 8765
WEB_DIR = Path(__file__).parent / "web"

CLIENT_ID = "ec684b8c687f479eadea3cb2ad83f5c6"
CLIENT_SECRET = "e1f31c211f28413186262d37a13fc84d"
TOKEN_URL = "https://account-public-service-prod.ol.epicgames.com/account/api/oauth/token"
CODES_BASE = "https://fngw-mcp-gc-livefn.ol.epicgames.com/fortnite/api/game/v2/friendcodes"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def log_message(self, format, *args):
        # Ruhigeres Logging
        sys.stderr.write("[%s] %s\n" % (self.log_date_time_string(), format % args))

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors_headers()
        self.end_headers()

    def do_POST(self):
        if self.path == "/api/token":
            self._handle_token()
        else:
            self.send_error(404)

    def do_GET(self):
        if self.path.startswith("/api/codes"):
            self._handle_codes()
        else:
            # Statische Dateien aus web/
            super().do_GET()

    def _cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")

    def _json_response(self, status: int, data: dict):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self._cors_headers()
        self.end_headers()
        self.wfile.write(body)

    def _handle_token(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
            code = payload.get("code", "").strip()
        except Exception:
            return self._json_response(400, {"error": "Ungültiges JSON"})

        if not code:
            return self._json_response(400, {"error": "Kein Code angegeben"})

        auth = base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET}".encode()).decode()
        data = f"grant_type=authorization_code&code={urllib.parse.quote(code)}".encode()

        req = urllib.request.Request(
            TOKEN_URL,
            data=data,
            headers={
                "Content-Type": "application/x-www-form-urlencoded",
                "Authorization": f"Basic {auth}",
            },
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                result = json.loads(resp.read().decode())
                return self._json_response(200, result)
        except urllib.error.HTTPError as e:
            try:
                err_body = json.loads(e.read().decode())
            except Exception:
                err_body = {"error": e.reason}
            return self._json_response(e.code, err_body)
        except Exception as e:
            return self._json_response(500, {"error": str(e)})

    def _handle_codes(self):
        from urllib.parse import urlparse, parse_qs

        qs = parse_qs(urlparse(self.path).query)
        account_id = qs.get("account_id", [None])[0]
        code_type = qs.get("type", ["epic"])[0]

        if not account_id:
            return self._json_response(400, {"error": "account_id fehlt"})

        auth_header = self.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return self._json_response(401, {"error": "Bearer Token fehlt"})

        url = f"{CODES_BASE}/{account_id}/{code_type}"
        req = urllib.request.Request(
            url,
            headers={"Authorization": auth_header},
            method="GET",
        )

        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                result = json.loads(resp.read().decode())
                return self._json_response(200, result)
        except urllib.error.HTTPError as e:
            try:
                err_body = json.loads(e.read().decode())
            except Exception:
                err_body = {"error": e.reason}
            return self._json_response(e.code, err_body)
        except Exception as e:
            return self._json_response(500, {"error": str(e)})


def main():
    import urllib.parse  # für quote im Token-Handler

    os.chdir(WEB_DIR)  # nicht wirklich nötig, aber sauber

    server = HTTPServer(("127.0.0.1", PORT), Handler)
    print(f"\n  Fortnite Founder Codes Checker")
    print(f"  → http://localhost:{PORT}\n")
    print("  Drücke Ctrl+C zum Beenden.\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer beendet.")
        server.server_close()


if __name__ == "__main__":
    main()
