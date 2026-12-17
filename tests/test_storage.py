import json
import pytest

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data, load_data


def test_save_and_load_data(tmp_path):
    """Test saving and restoring users, projects, and tasks."""

    database = tmp_path / "database.json"

    user = User("Evans", "evans@example.com")

    project = Project(
        "Website Development",
        "Build a business website",
        "2027-02-15",
        user
    )

    task = Task("Design homepage", user)
    project.add_task(task)

    save_data(database)

    # Load the saved records.
    users, projects, tasks = load_data(database)

    assert len(users) == 1
    assert len(projects) == 1
    assert len(tasks) == 1

    assert users[0].name == "Evans"
    assert projects[0].owner == users[0]
    assert tasks[0].assigned_to == users[0]
    assert tasks[0].project_id == projects[0].project_id


def test_missing_database_file(tmp_path):
    """Test that a missing database returns empty collections."""

    database = tmp_path / "missing.json"

    users, projects, tasks = load_data(database)

    assert users == []
    assert projects == []
    assert tasks == []


def test_malformed_json(tmp_path):
    """Test that malformed JSON raises a ValueError."""

    database = tmp_path / "database.json"
    database.write_text("{invalid json}", encoding="utf-8")

    with pytest.raises(ValueError):
        load_data(database)


def test_invalid_database_structure(tmp_path):
    """Test that an invalid database structure is rejected."""

    database = tmp_path / "database.json"

    database.write_text(
        json.dumps({"users": "invalid", "projects": [], "tasks": []}),
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_data(database)
