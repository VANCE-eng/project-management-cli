from models.person import Person


class User(Person):
    """Represents a user who owns projects."""

    users = []
    next_id = 1

    def __init__(self, name, email):
        """Initialize a user and inherit name and email from Person."""
        super().__init__(name, email)

        self.user_id = User.next_id
        User.next_id += 1

        self.projects = []

        User.users.append(self)

    @property
    def name(self):
        """Return the user's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Validate and update the user's name."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")

        self._name = value.strip()

    @property
    def email(self):
        """Return the user's email address."""
        return self._email

    @email.setter
    def email(self, value):
        """Validate and update the user's email address."""
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address.")

        self._email = value.strip()

    def add_project(self, project):
        """Add a project to this user's project collection."""
        self.projects.append(project)

    @classmethod
    def get_all_users(cls):
        """Return all users created during the current session."""
        return cls.users

    def __str__(self):
        """Return a readable user description."""
        return f"User {self.user_id}: {self.name} - {self.email}"
