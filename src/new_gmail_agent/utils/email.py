import re
from bs4 import BeautifulSoup

class Email:
    def __init__(self, email_id, subject, sender, date, body):
        self.email_id = email_id
        self.subject = subject
        self.sender = sender
        self.date = date
        self.body = body
        self.tags_to_remove = [
            'script', 'style', 'meta', 'link', 'head', 'title', 
            'iframe', 'svg', 'path', 'symbol', 'use', 'a'
        ]

    def clean_body(self):
        html_content = self.body
        if not html_content:
            return ""

        soup = BeautifulSoup(html_content, 'html.parser')
        for tag in self.tags_to_remove:
            for element in soup.find_all(tag):
                element.decompose()

        text = soup.get_text(separator='\n', strip=True)
        text = re.sub(r'\n+', '\n', text)
        text = re.sub(r'[ \t]+', ' ', text)
        self.body = text.strip()

    def __str__(self):
        return f"Subject: '{self.subject}'\nSender: '{self.sender}', Date: '{self.date}'\nBody: '{self.body[:100000]}...'"