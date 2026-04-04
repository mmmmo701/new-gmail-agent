import os
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent

# Paths to credentials
CREDENTIALS_PATH = BASE_DIR / "credentials.json"
TOKEN_PATH = BASE_DIR / "token.json"

SCOPES = [
    'https://www.googleapis.com/auth/gmail.modify',
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/userinfo.email', 
    'openid',
]

DEBUG_MODE = True  # Set to True to enable debug logging