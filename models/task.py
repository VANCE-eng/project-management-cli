class Task:
    """Represents a task belonging to a project."""

    tasks = []
    next_id = 1

    def __init__(self, title, assigned_to):
        """Initialize a task with a title and assigned user."""

        self.task_id = Task.next_id
        Task.next_id += 1

        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to
        self.project_id = None

        Task.tasks.append(self)

    @property
    def title(self):
        """Return the task title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and update the task title."""
        if not value or not value.strip():
            raise ValueError("Task title cannot be empty.")

        self._title = value.strip()

    @property
    def status(self):
        """Return the current task status."""
        return self._status

    @status.setter
    def status(self, value):
        """Allow only Pending or Completed task statuses."""
        allowed_statuses = ["Pending", "Completed"]

        if value not in allowed_statuses:
            raise ValueError(
                "Status must be Pending or Completed."
            )

        self._status = value

    def mark_complete(self):
        """Mark this task as completed."""
        self.status = "Completed"

    @classmethod
    def get_all_tasks(cls):
        """Return all tasks created during the current session."""
        return cls.tasks

    def __str__(self):
        """Return a readable task description."""
        return (
            f"Task {self.task_id}: {self.title} | "
            f"Status: {self.status} | "
            f"Assigned to: {self.assigned_to.name}"
        )
