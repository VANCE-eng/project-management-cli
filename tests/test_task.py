import pytest

from models.user import User
from models.project import Project
from models.task import Task


def test_task_creation():
    """Test that a task is created correctly."""

    user = User("Evans", "evans@example.com")
    task = Task("Design homepage", user)

    assert task.title == "Design homepage"
    assert task.status == "Pending"
    assert task.assigned_to == user
    assert task.task_id == 1


def test_task_completion():
    """Test that a task can be marked as completed."""

    user = User("Evans", "evans@example.com")
    task = Task("Design homepage", user)

    task.mark_complete()

    assert task.status == "Completed"


def test_task_title_validation():
    """Test that an empty task title is rejected."""

    user = User("Evans", "evans@example.com")

    with pytest.raises(ValueError):
        Task("", user)


def test_task_status_validation():
    """Test that an invalid task status is rejected."""

    user = User("Evans", "evans@example.com")
    task = Task("Design homepage", user)

    with pytest.raises(ValueError):
        task.status = "In Progress"


def test_task_project_relationship():
    """Test that a task belongs to its assigned project."""

    user = User("Evans", "evans@example.com")

    project = Project(
        "Website",
        "Build a website",
        "2027-02-15",
        user
    )

    task = Task("Design homepage", user)
    project.add_task(task)

    assert task in project.tasks
    assert task.project_id == project.project_id


def test_task_collection():
    """Test that tasks are stored in the task collection."""

    user = User("Evans", "evans@example.com")

    Task("Design homepage", user)
    Task("Build homepage", user)

    assert len(Task.get_all_tasks()) == 2
