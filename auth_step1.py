#!/usr/bin/env python3
"""Step 1: Generate auth URL (no PKCE) and print it."""
import json
import urllib.parse

with open("credentials.json") as f:
    config = json.load(f)["installed"]

SCOPES = [
    "https://mail.google.com/",
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/contacts",
    "https://www.googleapis.com/auth/contacts.readonly",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
    "openid",
]

params = {
    "client_id": config["client_id"],
    "redirect_uri": "http://localhost",
    "response_type": "code",
    "scope": " ".join(SCOPES),
    "access_type": "offline",
    "prompt": "consent",
}

url = config["auth_uri"] + "?" + urllib.parse.urlencode(params)
print(url)
