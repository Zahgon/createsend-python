import json

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py, validate_consent_to_track


class Transactional(CreateSendBase):
    """Represents transactional functionality."""

    def __init__(self, auth=None, client_id=None):
        self.client_id = client_id
        super().__init__(auth)

    def smart_email_list(self, status="all", client_id=None):
        """Gets the smart email list."""
        pass

    def smart_email_details(self, smart_email_id):
        """Gets the smart email details."""
        pass

    def smart_email_send(self, smart_email_id, to, consent_to_track, cc=None, bcc=None, attachments=None, data=None, add_recipients_to_list=None):
        """Sends the smart email."""
        pass

    def classic_email_send(self, subject, from_address, to, consent_to_track, client_id=None, cc=None, bcc=None, html=None, text=None, attachments=None, track_opens=True, track_clicks=True, inline_css=True, group=None, add_recipients_to_list=None):
        """Sends a classic email."""
        pass

    def classic_email_groups(self, client_id=None):
        """Gets the list of classic email groups."""
        pass

    def statistics(self, params={}):
        """Gets the statistics according to the parameters."""
        pass

    def message_timeline(self, params={}):
        """Gets the messages timeline according to the parameters."""
        pass

    def message_details(self, message_id, statistics=False, exclude_message_body=False):
        """Gets the details of this message."""
        pass

    def message_resend(self, message_id):
        """Resend the message."""
        pass
