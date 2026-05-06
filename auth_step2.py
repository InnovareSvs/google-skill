#!/usr/bin/env python3
"""Step 2: Exchange auth code for tokens and save token.json."""
import sys
import json
import urllib.parse
import urllib.request

if len(sys.argv) < 2:
    print("Usage: python auth_step2.py <redirect_url_or_code>")
    sys.exit(1)

arg = sys.argv[1].strip()

# Accept either the full redirect URL or just the code
if arg.startswith("http"):
    parsed = urllib.parse.urlparse(arg)
    params = urllib.parse.parse_qs(parsed.query)
    if "code" not in params:
        print(f"ERROR: No 'code' parameter in URL: {arg}")
        sys.exit(1)
    code = params["code"][0]
else:
    code = arg

with open("credentials.json") as f:
    config = json.load(f)["installed"]

data = urllib.parse.urlencode({
    "client_id": config["client_id"],
    "client_secret": config["client_secret"],
    "code": code,
    "redirect_uri": "http://localhost",
    "grant_type": "authorization_code",
}).encode()

req = urllib.request.Request(config["token_uri"], data=data, method="POST")
req.add_header("Content-Type", "application/x-www-form-urlencoded")

with urllib.request.urlopen(req) as resp:
    token_data = json.loads(resp.read())

# Build token.json in google-auth format
token = {
    "token": token_data.get("access_token"),
    "refresh_token": token_data.get("refresh_token"),
    "token_uri": config["token_uri"],
    "client_id": config["client_id"],
    "client_secret": config["client_secret"],
    "scopes": token_data.get("scope", "").split(),
    "expiry": None,
}

with open("token.json", "w") as f:
    json.dump(token, f, indent=2)

print(f"token.json saved.")
print(f"Access token: {token_data['access_token'][:30]}...")
print(f"Refresh token: {'yes' if token_data.get('refresh_token') else 'no'}")
