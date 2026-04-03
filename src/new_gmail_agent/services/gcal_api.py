import os.path
import json
from icalendar import Calendar
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from src.config import CREDENTIALS_PATH, TOKEN_PATH, SCOPES
from src.ui.text_io import TextIO, Constants

class GCalClient:
    def __init__(self):
        self.creds = None
        self.service = None
        self.authenticate()

    def _load_saved_accounts(self):
        

    def _select_saved_account(self):
        

    def _launch_browser_login(self):
        

    def _save_account(self, creds):
        

    def authenticate(self):
        

    def add_ics_event(self, ics_string):
        