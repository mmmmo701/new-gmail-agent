import pytest
from unittest.mock import MagicMock, patch
from new_gmail_agent.services.gmail_api import GmailClient

@pytest.fixture
def mock_ui():
    return MagicMock() # Fakes the UI class

def test_load_accounts_empty_when_no_file(mock_ui):
    # We "patch" os.path.exists to return False during this test
    with patch("os.path.exists", return_value=False):
        client = GmailClient(ui=mock_ui)
        accounts = client._load_saved_accounts()
        assert accounts == []

def test_extract_header_success():
    client = MagicMock(spec=GmailClient) # Don't even need real init
    headers = [
        {'name': 'Subject', 'value': 'Hello World'},
        {'name': 'From', 'value': 'test@gmail.com'}
    ]
    result = GmailClient._extract_header(None, headers, 'Subject')
    assert result == 'Hello World'