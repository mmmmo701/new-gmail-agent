import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
BASE_DIR = Path(__file__).parent.parent.parent
DOTENV_PATH = BASE_DIR / ".env"

load_status = load_dotenv(dotenv_path=DOTENV_PATH, verbose=True)

_DEBUG_MODE_STR = os.getenv("DEBUG_MODE", "False").lower()
DEBUG_MODE = _DEBUG_MODE_STR == "true"

# Google API Configuration
CREDENTIALS_PATH = BASE_DIR / "credentials.json"
TOKEN_PATH = BASE_DIR / "token.json"

SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/userinfo.email', 
    'openid',
]

# LLM Configuration

MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

## Categorization
CATEGORIZATION_SCHEMA = {
    "type": "object",
    "properties": {
        "reasoning": {
            "type": "string",
            "description": "A brief explanation of why this category fits."
        },
        "important-probability": {
            "type": "number",
            "description": "A number between 0 and 1 indicating the probability that this email belongs to the 'Important' category."
        },
        "event-probability": {
            "type": "number",
            "description": "A number between 0 and 1 indicating the probability that this email belongs to the 'Event' category."
        },
        "opportunities-probability": {
            "type": "number",
            "description": "A number between 0 and 1 indicating the probability that this email belongs to the 'Opportunities' category."
        },
        "unimportant-probability": {
            "type": "number",
            "description": "A number between 0 and 1 indicating the probability that this email belongs to the 'Unimportant' category."
        },
        "category": {
            "type": "string",
            "enum": ["Important", "Event", "Opportunities", "Unimportant"]
        }
    },
    "required": [
        "reasoning", 
        "important-probability", 
        "event-probability", 
        "opportunities-probability", 
        "unimportant-probability",
        "category"
    ] 
}

CATEGORIZATION_PROMPT = """
You are an intelligent email assistant. 
Your goal is to analyze the following email body and classify it into EXACTLY one of these categories.

Categories:
1. Important: Emails that are so important that there's gonna be big consequences if I don't respond, such as being fired from a job, suspension or expulsion.
2. Event: Only categorize as "Event" if there exists a specific date and time mentioned in the email that indicates a scheduled event, meeting, or appointment that I should attend or be aware of. If the email is about an event but does not mention a specific date and time, categorize it as "Opportunities" instead.
3. Opportunities: Emails that contains opportunities that I should consider, such as networking events, webinars, or potential collaborations. Remember, if the email contains a date and time for an event, it should be categorized as "Event", not "Opportunities".
4. Unimportant: Newsletters, promotional spam, social media notifications, or generic blasts.

Email Content:
"{email}"

Provide your response in JSON format. 
STEP 1: In the 'reasoning' field, explain your thought process in 1 sentence.
STEP 2: In the 'important-probability', 'event-probability', 'opportunities-probability', and 'unimportant-probability' fields, assign a probability between 0 and 1 for each category based on how likely it is that the email belongs to that category. The probabilities should add up to 1.
STEP 3: In the 'category' field, select the best matching category from the list above.
"""

CATEGORY_INDEX = {
    "Important": 0,
    "Event": 1,
    "Opportunities": 2,
    "Unimportant": 3
}

## Create Event
EVENT_SCHEMA = {
    "type": "object",
    "properties": {
        "reasoning": {
            "type": "string",
            "description": "A brief explanation of the event details extracted."
        },
        "summary": {"type": "string"},
        "description": {"type": "string"},
        "location": {"type": "string"},
        "start": {
            "type": "object",
            "properties": {
                "dateTime": {"type": "string"},
                "timeZone": {"type": "string"}
            },
            "required": ["dateTime"]
        },
        "end": {
            "type": "object",
            "properties": {
                "dateTime": {"type": "string"},
                "timeZone": {"type": "string"}
            },
            "required": ["dateTime"]
        }
    },
    "required": ["reasoning", "summary", "start", "end", "location", "description"]
}

CREATE_EVENT_PROMPT = """
You are an intelligent email assistant.
The following email has been categorized as an "Event". 
Your task is to extract the relevant information from the email body 
and create an .ics calendar event string that I can import into my calendar application.
The .ics string should include the event title, start time, end time, and description.
Email Content:
"{email}"

Provide your response in JSON format. 
STEP 1: In the 'reasoning' field, explain your thought process in 1 sentence.
STEP 2: In the 'summary' field, provide a concise title for the event.
STEP 3: In the 'description' field, provide a detailed description of the event, including any relevant information such as agenda, participants, or special instructions.
STEP 4: In the 'location' field, provide the location of the event if mentioned in the email. If no location is mentioned, leave this field empty.
STEP 5: In the 'start' field, provide the start date and time of the event in ISO 8601 format (e.g., "2024-01-30T14:00:00") and the time zone in IANA format (e.g., "America/New_York").
STEP 6: In the 'end' field, provide the end date and time of the event in ISO 8601 format and the time zone in IANA format (e.g., "America/New_York"). If the end time is not mentioned in the email, assume a default duration of 1 hour from the start time.
"""