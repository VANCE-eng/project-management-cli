class Person:
    """Base class representing a person in the system."""

    def __init__(self, name, email):
        """Initialize a person with a name and email."""
        self.name = name
        self.email = email

    def __str__(self):
        """Return a readable representation of the person."""
        return f"{self.name} ({self.email})"
