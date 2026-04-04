import enum

from pytz import UnknownTimeZoneError

from new_gmail_agent.ui import ui
from new_gmail_agent.ui.ui import UI
from new_gmail_agent.utils.email import Email
import ollama
import os
import json
import uuid
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from new_gmail_agent.ui.text_io import TextIO
from new_gmail_agent.config import CATEGORIZATION_SCHEMA, MODEL, CATEGORIZATION_PROMPT, CATEGORY_INDEX, DEBUG_MODE

class Category:
    def __init__(self, name: str, probabilities: list[float]):
        self.name: str = name
        self.probabilities: list[float] = probabilities

    def __str__(self):
        return f"Category(name={self.name}, probabilities={self.probabilities})"

    def from_json(json_data: dict):
        name = json_data.get("category", "Unknown")
        probabilities = [
            json_data.get("important-probability", 0),
            json_data.get("event-probability", 0),
            json_data.get("opportunities-probability", 0),
            json_data.get("unimportant-probability", 0)
        ]
        return Category(name, probabilities)
    
    def is_category_match(self):
        if self.name not in CATEGORY_INDEX:
            return False
        index = CATEGORY_INDEX[self.name]
        return self.probabilities[index] == max(self.probabilities)

class OllamaClient:
    def __init__(self, ui: UI, model=MODEL):
        self.model = model
        self.ui = ui

    def _one_categorize_email(self, email: Email) -> dict:
        prompt = CATEGORIZATION_PROMPT.format(email=email)
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    'role': 'system',
                    'content': 'You are an expert email categorizer. Output only valid JSON.'
                },
                {
                    'role': 'user',
                    'content': prompt  # This is your email data
                }
            ],
            format=CATEGORIZATION_SCHEMA
        )

        try:
            categorization = json.loads(response['message']['content'])
            return categorization
        except json.JSONDecodeError:
            self.ui.display_err("Failed to parse LLM response. Please check the response format.")
            return None
        
    def categorize_email(self, email: Email):
        for i in range(3):
            categorization = self._one_categorize_email(email)
            if not categorization:
                continue

            cat: Category = Category.from_json(categorization)
            self.ui.display_msg(f"LLM Categorization Attempt {i+1}: {cat}")
            if cat.is_category_match():
                self.ui.display_msg(f"Category '{cat.name}' has the highest probability. Accepting this categorization.")
                return cat.name

        if categorization:
            return categorization['category']
        else:
            return None

    def create_event(self, email: Email) -> dict:
        from new_gmail_agent.config import CREATE_EVENT_PROMPT, EVENT_SCHEMA

        prompt = CREATE_EVENT_PROMPT.format(email=email)
        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    'role': 'system',
                    'content': 'You are an expert email event creator. Output only valid JSON.'
                },
                {
                    'role': 'user',
                    'content': prompt 
                }
            ],
            format=EVENT_SCHEMA
        )

        try:
            event_data = json.loads(response['message']['content'])
            return event_data
        except json.JSONDecodeError:
            self.ui.display_err("Failed to parse LLM response for event creation. Please check the response format.")
            return None

    def generate_ics_string(self, event_dict: dict) -> str:
        from icalendar import Calendar, Event
        from pytz import timezone

        cal = Calendar()
        cal.add('prodid', '-//My Calendar Product//mxm.dk//')
        cal.add('version', '2.0')

        event = Event()
        event.add('summary', event_dict.get('summary', 'No Title'))
        event.add('description', event_dict.get('description', ''))
        event.add('location', event_dict.get('location', ''))

        start_dt = datetime.fromisoformat(event_dict['start']['dateTime'])
        end_dt = datetime.fromisoformat(event_dict['end']['dateTime'])

        try:
            tz_str = event_dict['start'].get('timeZone', 'UTC')
            tz = timezone(tz_str)
        except UnknownTimeZoneError:
            if DEBUG_MODE:
                self.ui.display_err(f"Warning: '{tz_str}' is not a valid timezone. Defaulting to UTC.")
            print(f"Warning: '{tz_str}' is not a valid timezone. Defaulting to UTC.")
            tz = timezone('UTC')

        event.add('dtstart', tz.localize(start_dt))
        event.add('dtend', tz.localize(end_dt))

        cal.add_component(event)
        return cal.to_ical().decode('utf-8')
