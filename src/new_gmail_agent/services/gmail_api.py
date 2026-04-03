class GmailClient:
    def __init__(self):
        self.creds = None
        self.service = None
        self.authenticate()

    def _load_saved_accounts(self):

    def _select_saved_account(self):

    def _launch_browser_login(self):

    def _save_account(self, creds):

    def authenticate(self):

    def get_unread_emails(self, limit=5):

    def get_email_details(self, message_id):

    def _extract_header(self, headers, name):

    def _parse_body(self, payload):

    def _decode_base64(self, data):