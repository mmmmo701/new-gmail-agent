import os.path
import base64
import json
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from new_gmail_agent.ui.ui import UI
from new_gmail_agent.config import CREDENTIALS_PATH, TOKEN_PATH, SCOPES
from google.oauth2 import id_token
from google.auth.transport.requests import Request

class GoogleClient:
    def __init__(self, ui: UI):
        self.creds = None
        self.ui = ui

    def _load_saved_accounts(self) -> list:
        if not os.path.exists(TOKEN_PATH):
            return []
        with open(TOKEN_PATH, 'r') as token_file:
            data = json.load(token_file)
        
        return data.get("accounts", [])

    def _select_saved_account(self, ui: UI) -> dict | None:
        accounts = self._load_saved_accounts()
        if not accounts:
            return None
        
        choices = [f"{acc['email']}" for acc in accounts]
        choices.append("Use a different account")
        selected_index = ui.prompt_choice("Select an account to use:", choices)

        if selected_index == len(choices) - 1:
            return None
        return accounts[selected_index]

    def _launch_browser_login(self) -> Credentials:
        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_PATH, SCOPES
        )
        self.creds = flow.run_local_server(
            port=0, 
            prompt='select_account'
        )
        return self.creds

    def _save_account(self, creds):
        accounts = self._load_saved_accounts()
        try:
            id_info = id_token.verify_oauth2_token(
                creds.id_token, 
                Request(), 
                creds.client_id
            )
            email = id_info.get("email")
        except Exception as e:
            self.ui.display_err(f"Could not decode ID token: {e}")
            return

        account_info = {
            "email": email,
            "token": creds.to_json()
        }

        for i, acc in enumerate(accounts):
            if acc["email"] == account_info["email"]:
                accounts[i] = account_info
                break
        else:
            accounts.append(account_info)

        with open(TOKEN_PATH, 'w') as token_file:
            json.dump({"accounts": accounts}, token_file, indent=4)

    def authenticate(self):
        selected_account = self._select_saved_account(self.ui)
        if selected_account:
            try:
                creds_data = json.loads(selected_account["token"])
                creds = Credentials.from_authorized_user_info(creds_data, SCOPES)
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                self.creds = creds
            except Exception: # If refresh fails, fallback to login
                self.creds = self._launch_browser_login()
                self._save_account(self.creds)
        else:
            self.creds = self._launch_browser_login()
            self._save_account(self.creds)

        if self.creds:
            self.service = build('gmail', 'v1', credentials=self.creds)