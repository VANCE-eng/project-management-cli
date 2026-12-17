import pytest

from models.user import User
from models.project import Project
from models.task import Task


@pytest.fixture(autouse=True)
def reset_model_data():
    """Reset model collections and IDs before every test."""

    User.users = []
    User.next_id = 1

    Project.projects = []
    Project.next_id = 1

    Task.tasks = []
    Task.next_id = 1

    yield
