import json

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py


class Client(CreateSendBase):
    """Represents a client and associated functionality."""

    def __init__(self, auth=None, client_id=None):
        self.client_id = client_id
        super().__init__(auth)

    def create(self, company, timezone, country):
        """Creates a client."""
        pass

    def details(self):
        """Gets the details of this client."""
        pass

    def campaigns(self, sent_from_date="", sent_to_date="", tags="", page=1, page_size=1000, order_direction="desc"):
        """Gets the sent campaigns belonging to this client."""
        pass

    def scheduled(self):
        """Gets the currently scheduled campaigns belonging to this client."""
        pass

    def drafts(self):
        """Gets the draft campaigns belonging to this client."""
        pass

    def tags(self):
        """Gets the list of tags belonging to this client."""
        pass

    def lists(self):
        """Gets the subscriber lists belonging to this client."""
        pass

    def lists_for_email(self, email_address):
        """Gets the lists across a client to which a subscriber with a particular
        email address belongs."""
        pass

    def segments(self):
        """Gets the segments belonging to this client."""
        pass

    def suppressionlist(self, page=1, page_size=1000, order_field="email", order_direction="asc"):
        """Gets this client's suppression list."""
        pass

    def suppress(self, email):
        """Adds email addresses to a client's suppression list"""
        pass

    def unsuppress(self, email):
        """Unsuppresses an email address by removing it from the the client's
        suppression list"""
        pass

    def templates(self):
        """Gets the templates belonging to this client."""
        pass

    def set_basics(self, company, timezone, country):
        pass

    def set_payg_billing(self, currency, can_purchase_credits, client_pays, markup_percentage,
                         markup_on_delivery=0, markup_per_recipient=0):
        """Sets the PAYG billing settings for this client."""
        pass

    def set_monthly_billing(self, currency, client_pays, markup_percentage, monthly_scheme=None):
        """Sets the monthly billing settings for this client."""
        pass

    def transfer_credits(self, credits, can_use_my_credits_when_they_run_out):
        """Transfer credits to or from this client.

        :param credits: An Integer representing the number of credits to transfer.
          This value may be either positive if you want to allocate credits from
          your account to the client, or negative if you want to deduct credits
          from the client back into your account.
        :param can_use_my_credits_when_they_run_out: A Boolean value representing
          which, if set to true, will allow the client to continue sending using
          your credits or payment details once they run out of credits, and if
          set to false, will prevent the client from using your credits to
          continue sending until you allocate more credits to them.
        :returns: An object of the following form representing the result:
          {
            AccountCredits # Integer representing credits in your account now
            ClientCredits # Integer representing credits in this client's
              account now
          }
        """
        pass

    def people(self):
        """gets people associated with the client"""
        pass

    def get_primary_contact(self):
        """retrieves the primary contact for this client"""
        pass

    def set_primary_contact(self, email):
        """assigns the primary contact for this client"""
        pass

    def delete(self):
        """Deletes this client."""
        pass

    def journeys(self):
        """Retrieves the journeys associated with the client"""
        pass

    def uri_for(self, action):
        pass
