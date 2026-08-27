"""Customer model."""


class User:
    """A customer record."""

    user_id = ""
    email = ""
    phone_number = ""
    created_at = ""

    def display_name(self):
        return self.email.split("@")[0]
