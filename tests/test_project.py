import pytest

from models.user import User
from models.project import Project


def test_project_creation():
    """Test that a project is created correctly."""

    user = User("Evans", "evans@example.com")

    project = Project(
        "Website Development",
        "Build a business website",
        "2027-02-15",
        user
    )

    assert project.title == "Website Development"
    assert project.description == "Build a business website"
    assert project.due_date == "2027-02-15"
    assert project.owner == user
    assert project.project_id == 1


def test_project_owner_relationship():
    """Test that a project is added to its owner's projects."""

    user = User("Evans", "evans@example.com")

    project = Project(
        "Website Development",
        "Build a website",
        "2027-02-15",
        user
    )

    assert project in user.projects


def test_project_title_validation():
    """Test that an empty project title is rejected."""

    user = User("Evans", "evans@example.com")

    with pytest.raises(ValueError):
        Project("", "Description", "2027-02-15", user)


def test_project_due_date_validation():
    """Test that an invalid due date is rejected."""

    user = User("Evans", "evans@example.com")

    with pytest.raises(ValueError):
        Project(
            "Website",
            "Description",
            "15-02-2027",
            user
        )


def test_project_collection():
    """Test that projects are stored in the project collection."""

    user = User("Evans", "evans@example.com")

    Project("Website", "Description", "2027-02-15", user)
    Project("Mobile App", "Description", "2027-03-15", user)

    assert len(Project.get_all_projects()) == 2
