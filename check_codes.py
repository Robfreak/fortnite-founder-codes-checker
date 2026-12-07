#!/usr/bin/env python3
"""
Fortnite Founder Codes Checker
Übernimmt möglichst viel Arbeit automatisch.
"""

import argparse
import sys
import time
import webbrowser
import requests
from requests.auth import HTTPBasicAuth

# Öffentliche Fortnite PC Client Credentials
CLIENT_ID = "ec684b8c687f479eadea3cb2ad83f5c6"
CLIENT_SECRET = "e1f31c211f28413186262d37a13fc84d"

TOKEN_URL = "https://account-public-service-prod.ol.epicgames.com/account/api/oauth/token"
FRIENDCODES_URL = "https://fngw-mcp-gc-livefn.ol.epicgames.com/fortnite/api/game/v2/friendcodes/{account_id}/{code_type}"
AUTH_URL = (
    "https://www.epicgames.com/id/api/redirect"
    f"?clientId={CLIENT_ID}&responseType=code"
)


def exchange_code(authorization_code: str) -> dict:
    """Tauscht den Authorization Code gegen Access Token und Account ID."""
    data = {
        "grant_type": "authorization_code",
        "code": authorization_code.strip(),
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}

    response = requests.post(
        TOKEN_URL,
        data=data,
        headers=headers,
        auth=HTTPBasicAuth(CLIENT_ID, CLIENT_SECRET),
        timeout=15,
    )

    if response.status_code != 200:
        print(f"\n[FEHLER] Token-Austausch fehlgeschlagen ({response.status_code})")
        try:
            err = response.json()
            print(f"       → {err.get('errorMessage') or err.get('error') or response.text}")
        except Exception:
            print(response.text)
        print("\nTipp: Der Code ist wahrscheinlich abgelaufen. Starte das Script neu und sei schneller.")
        sys.exit(1)

    return response.json()


def get_friend_codes(access_token: str, account_id: str, code_type: str) -> list:
    """Ruft die Friend Codes ab."""
    url = FRIENDCODES_URL.format(account_id=account_id, code_type=code_type)
    headers = {"Authorization": f"Bearer {access_token}"}

    response = requests.get(url, headers=headers, timeout=15)

    if response.status_code != 200:
        print(f"[FEHLER] Abruf für '{code_type}' fehlgeschlagen ({response.status_code})")
        print(response.text)
        return []

    return response.json()


def open_auth_page():
    """Öffnet die Auth-Seite im Browser."""
    print("[*] Öffne Epic Games Auth-Seite im Browser...")
    webbrowser.open(AUTH_URL)
    print()
    print("=" * 60)
    print("  1. Melde dich an (falls nötig)")
    print("  2. Du siehst eine JSON-Antwort")
    print("  3. Kopiere den Wert von \"authorizationCode\"")
    print("  4. Füge ihn hier ein und drücke Enter")
    print("=" * 60)
    print()
    print("WICHTIG: Der Code läuft nach wenigen Sekunden ab → sei schnell!")
    print()


def get_code_from_user() -> str:
    """Fragt den User nach dem Code und unterstützt Clipboard."""
    # Versuche Clipboard zu lesen (optional)
    try:
        import pyperclip
        clipboard = pyperclip.paste().strip()
        if len(clipboard) > 20 and clipboard.isalnum():
            print(f"[*] Etwas im Clipboard gefunden ({clipboard[:12]}...)")
            use = input("    Soll das verwendet werden? [J/n]: ").strip().lower()
            if use in ("", "j", "y", "ja", "yes"):
                return clipboard
    except ImportError:
        pass
    except Exception:
        pass

    code = input("Authorization Code hier einfügen: ").strip()
    if not code:
        print("[FEHLER] Kein Code eingegeben.")
        sys.exit(1)
    return code


def main():
    parser = argparse.ArgumentParser(
        description="Fortnite STW Founder Codes Checker – übernimmt den Großteil der Arbeit"
    )
    parser.add_argument(
        "--code",
        help="Authorization Code (wenn weggelassen, öffnet das Script den Browser)",
    )
    parser.add_argument(
        "--type",
        default="both",
        choices=["epic", "xbox", "both"],
        help="Code-Typ: epic, xbox oder both (Standard: both)",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Browser nicht automatisch öffnen",
    )
    args = parser.parse_args()

    # Code holen
    if args.code:
        auth_code = args.code.strip()
    else:
        if not args.no_browser:
            open_auth_page()
        else:
            print(f"Öffne diesen Link manuell:\n{AUTH_URL}\n")
        auth_code = get_code_from_user()

    print("\n[*] Tausche Authorization Code gegen Access Token...")
    token_data = exchange_code(auth_code)

    access_token = token_data.get("access_token")
    account_id = token_data.get("account_id")
    display_name = token_data.get("displayName", "Unbekannt")

    if not access_token or not account_id:
        print("[FEHLER] Unerwartete Token-Antwort:")
        print(token_data)
        sys.exit(1)

    print(f"[+] Erfolgreich angemeldet als: {display_name}")
    print(f"[+] Account ID: {account_id}")

    types_to_check = ["epic", "xbox"] if args.type == "both" else [args.type]

    found_any = False
    for code_type in types_to_check:
        print(f"\n[*] Rufe Founder Codes ab (Typ: {code_type})...")
        codes = get_friend_codes(access_token, account_id, code_type)

        if not codes:
            print(f"    → Keine Codes für '{code_type}' gefunden.")
        else:
            found_any = True
            print(f"[+] Gefundene Codes ({len(codes)}) für '{code_type}':")
            for i, entry in enumerate(codes, 1):
                if isinstance(entry, dict):
                    # Häufige Felder hübsch ausgeben
                    code_val = entry.get("code") or entry.get("friendCode") or entry
                    print(f"  {i}. {code_val}")
                    for k, v in entry.items():
                        if k not in ("code", "friendCode"):
                            print(f"       {k}: {v}")
                else:
                    print(f"  {i}. {entry}")

    if not found_any:
        print("\n[!] Keine Founder Codes gefunden.")
        print("    Mögliche Gründe:")
        print("    • Du hast keine Codes (Kauf nach 17. Juli 2018 oder bereits verbraucht)")
        print("    • Codes wurden nie generiert (STW-Menü nie geöffnet)")
        print("    • Account hat keine Founder-Edition")

    print("\nFertig.")


if __name__ == "__main__":
    main()
