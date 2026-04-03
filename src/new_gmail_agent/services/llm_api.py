import ollama
import os
import json
import uuid
from datetime import datetime, timedelta
from dotenv import load_dotenv
from src.prompts import CATEGORIZE_PROMPT, EVENT_EXTRACTION_PROMPT
from src.ui.text_io import TextIO, Constants

load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL", "phi3")

class OllamaClient:
    def __init__(self):
        self.category_schema = {}

        self.event_schema = {}

    def categorize_email(self, email_body):
        
    def create_event(self, email_body, email_date_str=None):

    def _validate_and_fix_event_data(self, data):

    def _generate_ics_string(self, data):
