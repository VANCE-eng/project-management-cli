import json
from pathlib import Path

from models.user import User
from models.project import Project
from models.task import Task


# Default location of the JSON database.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "database.json"


def save_data(file_path=DATA_FILE):
    """Save all users, projects, and tasks to a JSON file."""

    data = {
        "users": [
            {
                "user_id": user.user_id,
                "name": user.name,
                "email": user.email
            }
            for user in User.users
        ],

        "projects": [
            {
                "project_id": project.project_id,
                "title": project.title,
                "description": project.description,
                "due_date": project.due_date,
                "owner_id": project.owner.user_id
            }
            for project in Project.projects
        ],

        "tasks": [
            {
                "task_id": task.task_id,
                "title": task.title,
                "status": task.status,
                "assigned_to": task.assigned_to.user_id,
                "project_id": task.project_id
            }
            for task in Task.tasks
        ]
    }

    try:
        file_path = Path(file_path)
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully.")

    except OSError as error:
        raise OSError(f"Could not save database: {error}") from error


def load_data(file_path=DATA_FILE):
    """Load users, projects, and tasks from the JSON database."""

    file_path = Path(file_path)

    if not file_path.exists():
        print("Database not found. Starting with empty data.")
        return [], [], []

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Database must contain a JSON object.")

        for key in ("users", "projects", "tasks"):
            if not isinstance(data.get(key, []), list):
                raise ValueError(f"Database field '{key}' must be a list.")

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Database contains malformed JSON: {error}"
        ) from error

    except OSError as error:
        raise OSError(f"Could not read database: {error}") from error

    # Reset in-memory collections before loading.
    User.users = []
    Project.projects = []
    Task.tasks = []

    # Reconstruct users.
    users_by_id = {}

    for item in data.get("users", []):
        user = User(item["name"], item["email"])
        user.user_id = item["user_id"]
        users_by_id[user.user_id] = user

    # Reconstruct projects and their owners.
    projects_by_id = {}

    for item in data.get("projects", []):
        owner = users_by_id[item["owner_id"]]

        project = Project(
            item["title"],
            item["description"],
            item["due_date"],
            owner
        )

        project.project_id = item["project_id"]
        projects_by_id[project.project_id] = project

    # Reconstruct tasks and their relationships.
    for item in data.get("tasks", []):
        assigned_user = users_by_id[item["assigned_to"]]

        task = Task(item["title"], assigned_user)
        task.task_id = item["task_id"]
        task.status = item["status"]

        project = projects_by_id[item["project_id"]]
        project.add_task(task)

    # Continue ID numbering from the highest existing ID.
    User.next_id = max(users_by_id.keys(), default=0) + 1

    Project.next_id = max(projects_by_id.keys(), default=0) + 1

    Task.next_id = max(
        (task.task_id for task in Task.tasks),
        default=0
    ) + 1

    print("Data loaded successfully.")

    return User.users, Project.projects, Task.tasks
