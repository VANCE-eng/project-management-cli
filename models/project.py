from datetime import datetime


class Project:
    """Represents a project owned by a user."""

    projects = []
    next_id = 1

    def __init__(self, title, description, due_date, owner):
        """Initialize a project with its details and owner."""
        self.project_id = Project.next_id
        Project.next_id += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner = owner
        self.tasks = []

        Project.projects.append(self)
        owner.add_project(self)

    @property
    def title(self):
        """Return the project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and update the project title."""
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    @property
    def due_date(self):
        """Return the project's due date."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        """Validate the project due date."""
        try:
            datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            raise ValueError(
                "Due date must use YYYY-MM-DD format."
            )
        self._due_date = value

    def add_task(self, task):
        """Add a task to this project and record its project ID."""
        if task in self.tasks:
            return

        if task.project_id is not None:
            raise ValueError(
                "This task already belongs to another project."
            )

        task.project_id = self.project_id
        self.tasks.append(task)

    def list_tasks(self):
        """Return all tasks belonging to this project."""
        return self.tasks

    @classmethod
    def get_all_projects(cls):
        """Return all projects created during the current session."""
        return cls.projects

    def __str__(self):
        """Return a readable project description."""
        return (
            f"Project {self.project_id}: {self.title} | "
            f"Due: {self.due_date} | Owner: {self.owner.name}"
        )
