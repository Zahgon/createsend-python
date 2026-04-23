import json

from createsend.createsend import CreateSendBase
from createsend.utils import json_to_py


class Segment(CreateSendBase):
    """Represents a subscriber list segment and associated functionality."""

    def __init__(self, auth=None, segment_id=None):
        self.segment_id = segment_id
        super().__init__(auth)

    def create(self, list_id, title, rulegroups):
        """Creates a new segment."""
        pass

    def update(self, title, rulegroups):
        """Updates this segment."""
        pass

    def add_rulegroup(self, rulegroup):
        """Adds a rulegroup to this segment."""
        pass

    def subscribers(self, date="", page=1, page_size=1000, order_field="email", order_direction="asc", include_tracking_information=False):
        """Gets the active subscribers in this segment."""
        pass

    def details(self):
        """Gets the details of this segment"""
        pass

    def clear_rules(self):
        """Clears all rules of this segment."""
        pass

    def delete(self):
        """Deletes this segment."""
        pass

    def uri_for(self, action):
        pass
