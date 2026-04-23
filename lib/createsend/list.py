import json
from urllib.parse import quote

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py


class List(CreateSendBase):
    """Represents a subscriber list and associated functionality."""

    def __init__(self, auth=None, list_id=None):
        self.list_id = list_id
        super().__init__(auth)

    def create(self, client_id, title, unsubscribe_page, confirmed_opt_in,
               confirmation_success_page, unsubscribe_setting="AllClientLists"):
        """Creates a new list for a client."""
        pass

    def delete(self):
        """Deletes this list."""
        pass

    def create_custom_field(self, field_name, data_type, options=[],
                            visible_in_preference_center=True):
        """Creates a new custom field for this list."""
        pass

    def update_custom_field(self, custom_field_key, field_name,
                            visible_in_preference_center):
        """Updates a custom field belonging to this list."""
        pass

    def delete_custom_field(self, custom_field_key):
        """Deletes a custom field associated with this list."""
        pass

    def update_custom_field_options(self, custom_field_key, new_options,
                                    keep_existing_options):
        """Updates the options of a multi-optioned custom field on this list."""
        pass

    def details(self):
        """Gets the details of this list."""
        pass

    def custom_fields(self):
        """Gets the custom fields for this list."""
        pass

    def segments(self):
        """Gets the segments for this list."""
        pass

    def stats(self):
        """Gets the stats for this list."""
        pass

    def active(self, date="", page=1, page_size=1000, order_field="email", order_direction="asc", include_tracking_preference=False):
        """Gets the active subscribers for this list."""
        pass

    def unconfirmed(self, date="", page=1, page_size=1000, order_field="email", order_direction="asc", include_tracking_preference=False):
        """Gets the unconfirmed subscribers for this list."""
        pass

    def bounced(self, date="", page=1, page_size=1000, order_field="email", order_direction="asc", include_tracking_preference=False):
        """Gets the bounced subscribers for this list."""
        pass

    def unsubscribed(self, date="", page=1, page_size=1000, order_field="email", order_direction="asc", include_tracking_preference=False):
        """Gets the unsubscribed subscribers for this list."""
        pass

    def deleted(self, date="", page=1, page_size=1000, order_field="email", order_direction="asc", include_tracking_preference=False):
        """Gets the deleted subscribers for this list."""
        pass

    def update(self, title, unsubscribe_page, confirmed_opt_in,
               confirmation_success_page, unsubscribe_setting="AllClientLists",
               add_unsubscribes_to_supp_list=False, scrub_active_with_supp_list=False):
        """Updates this list."""
        pass

    def webhooks(self):
        """Gets the webhooks for this list."""
        pass

    def create_webhook(self, events, url, payload_format):
        """Creates a new webhook for the specified events (an array of strings). 
        Valid events are "Subscribe", "Deactivate", and "Update".
        Valid payload formats are "json", and "xml"."""
        pass

    def test_webhook(self, webhook_id):
        """Tests that a post can be made to the endpoint specified for the webhook
        identified by webhook_id."""
        pass

    def delete_webhook(self, webhook_id):
        """Deletes a webhook associated with this list."""
        pass

    def activate_webhook(self, webhook_id):
        """Activates a webhook associated with this list."""
        pass

    def deactivate_webhook(self, webhook_id):
        """De-activates a webhook associated with this list."""
        pass

    def uri_for(self, action):
        pass
