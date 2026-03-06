#OAuth login flow for desktop/local apps
from google_auth_oauthlib.flow import InstalledAppFlow
#creates service clients (Docs/Drive)
from googleapiclient.discovery import build
#loads stored login tokens
from google.oauth2.credentials import Credentials
#used to refresh expired tokens
from google.auth.transport.requests import Request
import os

# OAuth permissions the app requests (Docs + Drive access)
SCOPES = [
    "https://www.googleapis.com/auth/documents",
    "https://www.googleapis.com/auth/drive"
]

# stores OAuth access and refresh tokens after login
TOKEN_FILE = "token.json"

#returns authenticated API clients for Docs and Drive
def get_services():
    creds = None

    # load saved OAuth credentials if they exist
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(
            TOKEN_FILE, SCOPES
        )

    #if credentials missing or invalid
    if not creds or not creds.valid:
        
        # refresh if token expired
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
            
        # otherwise run OAuth login flow
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "oauth_credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    #API clients are built for Docs and Drive
    docs_service = build("docs", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)

    return docs_service, drive_service