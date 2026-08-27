"""Customer model."""


class User:
    """A customer record."""

    user_id = ""
    email = ""
    created_at = ""

    def display_name(self):
        return self.email.split("@")[0]
