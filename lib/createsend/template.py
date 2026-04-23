import json

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py


class Template(CreateSendBase):
    """Represents an email template and associated functionality."""

    def __init__(self, auth=None, template_id=None):
        self.template_id = template_id
        super().__init__(auth)

    def create(self, client_id, name, html_url, zip_url):
        """Creates a new email template."""
        pass

    def details(self):
        """Gets the details of this email template."""
        pass

    def update(self, name, html_url, zip_url):
        """Updates this email template."""
        pass

    def delete(self):
        """Deletes this email template."""
        pass
