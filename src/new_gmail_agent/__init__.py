from new_gmail_agent.services.gmail_api import GmailClient
from new_gmail_agent.services.gcal_api import GCalClient
from new_gmail_agent.services.llm_api import OllamaClient
from new_gmail_agent.ui.text_io import TextIO

def main():
    ui = TextIO()
    gmail_client = GmailClient(ui)
    gmail_client.authenticate()
    if not gmail_client.service:
        ui.display("Failed to authenticate with Gmail. Please check your credentials and try again.")
        return
    
    emails: dict = gmail_client.get_unread_emails(limit=5)
    if not emails:
        ui.display("No unread emails found.")
        return
    for email in emails:
        details = gmail_client.get_email_details(email['id'])
        subject = gmail_client._parse_subject(details['payload']['headers'])
        sender = gmail_client._parse_from(details['payload']['headers'])
        body = gmail_client._parse_body(details['payload'])

        print(f"Subject: {subject}")
        print(f"From: {sender}")
        print(f"Body: {body}")

if __name__ == "__main__":
    main()
