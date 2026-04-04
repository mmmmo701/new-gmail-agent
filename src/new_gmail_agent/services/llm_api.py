import ollama
import os
import json
import uuid
from datetime import datetime, timedelta
from dotenv import load_dotenv
from new_gmail_agent.ui.text_io import TextIO

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL", "phi3")

class OllamaClient:
    def __init__(self):
        self.category_schema = {}

        self.event_schema = {}

    def categorize_email(self, email_body):
        pass

    def create_event(self, email_body, email_date_str=None):
        pass

    def _validate_and_fix_event_data(self, data):
        pass

    def _generate_ics_string(self, data):
        pass
