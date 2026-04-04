import os.path
import base64
import json
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from new_gmail_agent.services.google_api import GoogleClient
from new_gmail_agent.ui.ui import UI
from new_gmail_agent.config import CREDENTIALS_PATH, TOKEN_PATH, SCOPES
from google.oauth2 import id_token
from google.auth.transport.requests import Request

class GmailClient(GoogleClient):
    def __init__(self, ui: UI):
        super().__init__(ui)
        self.service = None

    def get_emails(self, limit=5):
        results = self.service.users().messages().list(
            userId='me', 
            q='in:inbox',
            maxResults=limit
        ).execute()
        messages = results.get('messages', [])
        return messages

    def get_email_details(self, message_id) -> dict:
        message = self.service.users().messages().get(
            userId='me',
            id=message_id
        ).execute()
        return message

    def _extract_header(self, headers, name) -> str | None:
        for header in headers:
            if header['name'] == name:
                return header['value']
        return None
    
    def _parse_subject(self, headers) -> str:
        subject = self._extract_header(headers, 'Subject')
        return subject if subject else "(No Subject)"
    
    def _parse_sender(self, headers) -> str:
        sender = self._extract_header(headers, 'From')
        return sender if sender else "(Unknown Sender)"

    def _parse_date(self, headers) -> str:
        date = self._extract_header(headers, 'Date')
        return date if date else "(Unknown Date)"

    def _parse_body(self, payload)-> str:
        if 'body' in payload and 'data' in payload['body']:
            return self._decode_base64(payload['body']['data'])

        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    return self._decode_base64(part['body']['data'])
                elif part['mimeType'] == 'text/html':
                    return self._decode_base64(part['body']['data'])
                
                if 'parts' in part:
                    result = self._parse_body(part)
                    if result:
                        return result
        else:
            return self._decode_base64(payload['body']['data'])
        
        return "(No content found)"

    def _decode_base64(self, data) -> str:
        decoded_bytes = base64.urlsafe_b64decode(data)
        return decoded_bytes.decode('utf-8')
