import json

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py


class Administrator(CreateSendBase):
    """Represents an administrator and associated functionality."""

    def __init__(self, auth=None, email_address=None):
        self.email_address = email_address
        super().__init__(auth)

    def get(self, email_address=None):
        """Gets an administrator by  email address."""
        params = {"email": email_address or self.email_address}
        response = self._get("/admins.json", params=params)
        return json_to_py(response)

    def add(self, email_address, name):
        """Adds an administrator to an account."""
        pass

    def update(self, new_email_address, name):
        """Updates the details for an administrator."""
        pass

    def delete(self):
        """Deletes the administrator from the account."""
        pass
