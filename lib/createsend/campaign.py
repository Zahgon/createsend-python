import json

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py


class Campaign(CreateSendBase):
    """Represents a campaign and provides associated functionality."""

    def __init__(self, auth=None, campaign_id=None):
        self.campaign_id = campaign_id
        super().__init__(auth)

    def create(self, client_id, subject, name, from_name, from_email, reply_to, html_url,
               text_url, list_ids, segment_ids):
        """Creates a new campaign for a client.

        :param client_id: String representing the ID of the client for whom the
          campaign will be created.
        :param subject: String representing the subject of the campaign.
        :param name: String representing the name of the campaign.
        :param from_name: String representing the from name for the campaign.
        :param from_email: String representing the from address for the campaign.
        :param reply_to: String representing the reply-to address for the campaign.
        :param html_url: String representing the URL for the campaign HTML content.
        :param text_url: String representing the URL for the campaign text content.
          Note that text_url is optional and if None or an empty string, text
          content will be automatically generated from the HTML content.
        :param list_ids: Array of Strings representing the IDs of the lists to
          which the campaign will be sent.
        :param segment_ids: Array of Strings representing the IDs of the segments to
          which the campaign will be sent.
        :returns String representing the ID of the newly created campaign.
        """
        pass

    def create_from_template(self, client_id, subject, name, from_name,
                             from_email, reply_to, list_ids, segment_ids, template_id, template_content):
        """Creates a new campaign for a client, from a template.

        :param client_id: String representing the ID of the client for whom the
          campaign will be created.
        :param subject: String representing the subject of the campaign.
        :param name: String representing the name of the campaign.
        :param from_name: String representing the from name for the campaign.
        :param from_email: String representing the from address for the campaign.
        :param reply_to: String representing the reply-to address for the campaign.
        :param list_ids: Array of Strings representing the IDs of the lists to
          which the campaign will be sent.
        :param segment_ids: Array of Strings representing the IDs of the segments to
          which the campaign will be sent.
        :param template_id: String representing the ID of the template on which
          the campaign will be based.
        :param template_content: Hash representing the content to be used for the
          editable areas of the template. See documentation at
          campaignmonitor.com/api/campaigns/#creating_a_campaign_from_template
          for full details of template content format.
        :returns String representing the ID of the newly created campaign.
        """
        pass

    def send_preview(self, recipients, personalize="fallback"):
        """Sends a preview of this campaign."""
        pass

    def send(self, confirmation_email, send_date="immediately"):
        """Sends this campaign."""
        pass

    def unschedule(self):
        """Unschedules this campaign if it is currently scheduled."""
        pass

    def delete(self):
        """Deletes this campaign."""
        pass

    def summary(self):
        """Gets a summary of this campaign"""
        pass

    def email_client_usage(self):
        """Gets the email clients that subscribers used to open the campaign"""
        pass

    def lists_and_segments(self):
        """Retrieves the lists and segments to which this campaaign will be (or was) sent."""
        pass

    def recipients(self, page=1, page_size=1000, order_field="email", order_direction="asc"):
        """Retrieves the recipients of this campaign."""
        pass

    def opens(self, date="", page=1, page_size=1000, order_field="date", order_direction="asc"):
        """Retrieves the opens for this campaign."""
        pass

    def clicks(self, date="", page=1, page_size=1000, order_field="date", order_direction="asc"):
        """Retrieves the subscriber clicks for this campaign."""
        pass

    def unsubscribes(self, date="", page=1, page_size=1000, order_field="date", order_direction="asc"):
        """Retrieves the unsubscribes for this campaign."""
        pass

    def spam(self, date="", page=1, page_size=1000, order_field="date", order_direction="asc"):
        """Retrieves the spam complaints for this campaign."""
        pass

    def bounces(self, date="", page=1, page_size=1000, order_field="date", order_direction="asc"):
        """Retrieves the bounces for this campaign."""
        pass

    def uri_for(self, action):
        pass
