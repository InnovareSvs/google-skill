import os
import sys
from urllib.parse import urlparse, parse_qs
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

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

TOKEN_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "token.json")
CREDS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "credentials.json")


def get_credentials():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDS_FILE):
                raise FileNotFoundError(
                    "credentials.json not found. Download it from Google Cloud Console "
                    "(OAuth 2.0 > Desktop app) and place it in the project root."
                )
            creds = _manual_auth_flow()
        with open(TOKEN_FILE, "w") as f:
            f.write(creds.to_json())
    return creds


def _manual_auth_flow():
    """Headless OAuth flow: prints URL, reads redirect URL from stdin."""
    flow = InstalledAppFlow.from_client_secrets_file(CREDS_FILE, SCOPES)
    flow.redirect_uri = "http://localhost"

    auth_url, _ = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )

    print("\n" + "=" * 60)
    print("GOOGLE AUTHORIZATION REQUIRED")
    print("=" * 60)
    print("\n1. Open this URL in your browser:\n")
    print(f"   {auth_url}\n")
    print("2. Sign in and grant all permissions.")
    print("3. You will be redirected to a localhost URL that fails to load.")
    print("4. Copy that full URL from your browser's address bar and paste it below.\n")

    redirect_url = input("Paste the redirect URL here: ").strip()

    parsed = urlparse(redirect_url)
    params = parse_qs(parsed.query)

    if "code" not in params:
        raise ValueError(f"No authorization code found in URL: {redirect_url}")

    code = params["code"][0]
    flow.fetch_token(code=code)
    return flow.credentials
