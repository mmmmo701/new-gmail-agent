import os.path
import json
from icalendar import Calendar
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from new_gmail_agent.config import CREDENTIALS_PATH, TOKEN_PATH, SCOPES
from new_gmail_agent.services.google_api import GoogleClient
from new_gmail_agent.ui.text_io import TextIO
from new_gmail_agent.ui.ui import UI

class GCalClient(GoogleClient):
    def __init__(self, ui: UI):
        super().__init__(ui)
        self.calendar_service = None

    def add_ics_event(self, ics_string):
        try:
            cal = Calendar.from_ical(ics_string)
            event = next(component for component in cal.walk() if component.name == "VEVENT")
            event_body = event.to_ical().decode('utf-8')

            created_event = self.calendar_service.events().import_(
                calendarId='primary',
                body=event_body
            ).execute()
            return created_event
        except Exception as e:
            self.ui.display_msg(f"Error adding event to Google Calendar: {e}")
            return None