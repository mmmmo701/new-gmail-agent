import os.path
import json
from icalendar import Calendar
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from new_gmail_agent.config import CREDENTIALS_PATH, TOKEN_PATH, SCOPES
from new_gmail_agent.ui.text_io import TextIO

class GCalClient:
    def __init__(self):
        self.creds = None
        self.service = None
        self.authenticate()

    def _load_saved_accounts(self):
        pass

    def _select_saved_account(self):
        pass

    def _launch_browser_login(self):
        pass

    def _save_account(self, creds):
        pass

    def authenticate(self):
        pass

    def add_ics_event(self, ics_string):
        pass