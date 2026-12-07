#!/usr/bin/env python3
"""
Fortnite Founder Codes Checker
Automatisiert den Prozess aus dem öffentlichen HTTPie-Guide.
"""

import argparse
import sys
import requests
from requests.auth import HTTPBasicAuth

# Öffentliche Fortnite PC Client Credentials (ändern sich selten)
CLIENT_ID = "ec684b8c687f479eadea3cb2ad83f5c6"
CLIENT_SECRET = "e1f31c211f28413186262d37a13fc84d"

TOKEN_URL = "https://account-public-service-prod.ol.epicgames.com/account/api/oauth/token"
FRIENDCODES_URL = "https://fngw-mcp-gc-livefn.ol.epicgames.com/fortnite/api/game/v2/friendcodes/{account_id}/{code_type}"


def exchange_code(authorization_code: str) -> dict:
    """Tauscht den Authorization Code gegen Access Token und Account ID."""
    data = {
        "grant_type": "authorization_code",
        "code": authorization_code.strip(),
    }
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
    }

    response = requests.post(
        TOKEN_URL,
        data=data,
        headers=headers,
        auth=HTTPBasicAuth(CLIENT_ID, CLIENT_SECRET),
        timeout=15,
    )

    if response.status_code != 200:
        print(f"[FEHLER] Token-Austausch fehlgeschlagen: {response.status_code}")
        print(response.text)
        sys.exit(1)

    return response.json()


def get_friend_codes(access_token: str, account_id: str, code_type: str = "epic") -> list:
    """Ruft die Friend Codes für den angegebenen Account ab."""
    url = FRIENDCODES_URL.format(account_id=account_id, code_type=code_type)
    headers = {
        "Authorization": f"Bearer {access_token}",
    }

    response = requests.get(url, headers=headers, timeout=15)

    if response.status_code != 200:
        print(f"[FEHLER] Friend Codes Abruf fehlgeschlagen: {response.status_code}")
        print(response.text)
        sys.exit(1)

    return response.json()


def main():
    parser = argparse.ArgumentParser(
        description="Fortnite STW Founder Codes Checker"
    )
    parser.add_argument(
        "--code",
        required=True,
        help="Der authorizationCode aus dem Epic Redirect",
    )
    parser.add_argument(
        "--type",
        default="epic",
        choices=["epic", "xbox"],
        help="Code-Typ: epic oder xbox (Standard: epic)",
    )
    args = parser.parse_args()

    print("[*] Tausche Authorization Code gegen Access Token...")
    token_data = exchange_code(args.code)

    access_token = token_data.get("access_token")
    account_id = token_data.get("account_id")
    display_name = token_data.get("displayName", "Unbekannt")

    if not access_token or not account_id:
        print("[FEHLER] Unerwartete Token-Antwort:")
        print(token_data)
        sys.exit(1)

    print(f"[+] Erfolgreich angemeldet als: {display_name}")
    print(f"[+] Account ID: {account_id}")
    print(f"[*] Rufe Founder Codes ab (Typ: {args.type})...")

    codes = get_friend_codes(access_token, account_id, args.type)

    if not codes:
        print("\n[!] Keine Codes gefunden.")
        print("    Mögliche Gründe:")
        print("    - Du hast keine Founder Codes (Kauf nach dem 17. Juli 2018 oder Codes bereits verwendet)")
        print("    - Die Codes wurden nie generiert (Menu nie geöffnet)")
        print("    - Falscher code_type (versuche --type xbox)")
    else:
        print(f"\n[+] Gefundene Codes ({len(codes)}):")
        for i, code_entry in enumerate(codes, 1):
            # Die genaue Struktur kann variieren; wir geben alles aus
            print(f"  {i}. {code_entry}")

    print("\nFertig.")


if __name__ == "__main__":
    main()
