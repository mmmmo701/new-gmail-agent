from new_gmail_agent.services.llm_api import OllamaClient
from new_gmail_agent.ui.text_io import TextIO
from new_gmail_agent.ui.ui import UI
from new_gmail_agent.utils.email import Email

def test_llm_create_event():
    test_email: Email = Email(
        email_id="test123",
        subject="Team Meeting on Project X",
        sender="john.doe@example.com",
        date="2024-01-30T10:00:00Z",
        body=(
            "Hi Team,\n\n"
            "We have a scheduled meeting to discuss the progress on Project X.\n"
            "Please find the details below:\n\n"
            "Date: January 30, 2024\n"
            "Time: 2:00 PM - 3:00 PM (EST)\n"
            "Location: Conference Room A\n"
            "Agenda:\n"
            "- Project updates\n"
            "- Roadblocks\n"
            "- Next steps\n\n"
            "Please let me know if you have any questions.\n\n"
            "Best,\n"
            "John"
        )
    )

    ui = TextIO()
    ollama_client = OllamaClient(ui)
    event_details = ollama_client.create_event(test_email)
    print(event_details)
    assert event_details is not None
    assert "reasoning" in event_details
    assert "summary" in event_details
    assert "description" in event_details
    assert "location" in event_details
    assert "start" in event_details
    assert "end" in event_details