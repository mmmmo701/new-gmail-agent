from new_gmail_agent.services.gmail_api import GmailClient
from new_gmail_agent.services.gcal_api import GCalClient
from new_gmail_agent.services.llm_api import OllamaClient
from new_gmail_agent.ui.text_io import TextIO
from new_gmail_agent.ui.ui import UI
from new_gmail_agent.utils.email import Email

def get_emails(ui: UI) -> list[Email]:
    gmail_client = GmailClient(ui)
    gmail_client.authenticate()
    if not gmail_client.service:
        ui.display_err("Failed to authenticate with Gmail. Please check your credentials and try again.")
        return []
    
    email_data: dict = gmail_client.get_emails(limit=5)
    if not email_data:
        ui.display_err("No emails found.")
        return []
    
    emails: list[Email] = []
    for email in email_data:
        details = gmail_client.get_email_details(email['id'])
        subject = gmail_client._parse_subject(details['payload']['headers'])
        sender = gmail_client._parse_sender(details['payload']['headers'])
        date = gmail_client._parse_date(details['payload']['headers'])
        body = gmail_client._parse_body(details['payload'])

        email_obj = Email(email_id=email['id'], subject=subject, sender=sender, date=date, body=body)
        email_obj.clean_body()
        emails.append(email_obj)

    return emails

def categorize_emails(ui: UI, ollama_client: OllamaClient, emails: list[Email]) -> dict[str, str]:
    categorized_emails = {}
    for email in emails:
        category = ollama_client.categorize_email(email)
        categorized_emails[email.email_id] = category
        ui.display_msg(f"Email '{email.subject}' categorized as '{category}'\n\n")
    return categorized_emails

def create_events(ui: UI, ollama_client: OllamaClient, emails: list[Email], categorized_emails: dict[str, str]):
    for email in emails:
        category = categorized_emails.get(email.email_id, "Unknown")
        if category == "Event":
            event_details = ollama_client.create_event(email)
            if event_details:
                event_dict = ollama_client.create_event(event_details)
                event_ics = ollama_client.generate_ics_string(event_dict)
                ui.display_msg(f"\n\nCreated calendar event for email '{email.subject}':\n{event_ics}")
            else:
                ui.display_err(f"Failed to create event for email '{email.subject}'")

def main():
    ui = TextIO()
    emails = get_emails(ui)

    ollama_client = OllamaClient(ui)
    categorized_emails = categorize_emails(ui, ollama_client, emails)
    create_events(ui, ollama_client, emails, categorized_emails)

        

if __name__ == "__main__":
    main()
