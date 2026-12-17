import pytest

import main as cli
import utils.storage as storage


@pytest.fixture
def cli_database(tmp_path, monkeypatch):
    """Use a temporary JSON database for CLI tests."""

    database = tmp_path / "test_database.json"

    monkeypatch.setattr(
        cli,
        "load_data",
        lambda: storage.load_data(database)
    )

    monkeypatch.setattr(
        cli,
        "save_data",
        lambda: storage.save_data(database)
    )

    return database


def test_add_and_list_user(cli_database, capsys):
    """Test adding and displaying a user through the CLI."""

    cli.main([
        "add-user",
        "--name", "Evans",
        "--email", "evans@example.com"
    ])

    cli.main(["list-users"])

    output = capsys.readouterr().out

    assert "Evans" in output
    assert "evans@example.com" in output


def test_add_and_list_project(cli_database, capsys):
    """Test creating and displaying a project through the CLI."""

    cli.main([
        "add-user",
        "--name", "Evans",
        "--email", "evans@example.com"
    ])

    cli.main([
        "add-project",
        "--user-id", "1",
        "--title", "Website Development",
        "--description", "Build a website",
        "--due-date", "2027-02-15"
    ])

    cli.main(["list-projects"])

    output = capsys.readouterr().out

    assert "Website Development" in output
    assert "Evans" in output


def test_add_and_complete_task(cli_database, capsys):
    """Test adding and completing a task through the CLI."""

    cli.main([
        "add-user",
        "--name", "Evans",
        "--email", "evans@example.com"
    ])

    cli.main([
        "add-project",
        "--user-id", "1",
        "--title", "Website",
        "--description", "Build a website",
        "--due-date", "2027-02-15"
    ])

    cli.main([
        "add-task",
        "--project-id", "1",
        "--title", "Design homepage",
        "--assigned-to", "1"
    ])

    cli.main([
        "complete-task",
        "--task-id", "1"
    ])

    cli.main(["list-tasks"])

    output = capsys.readouterr().out

    assert "Design homepage" in output
    assert "Completed" in output


def test_update_user_command(cli_database, capsys):
    """Test updating a user through the CLI."""

    cli.main([
        "add-user",
        "--name", "Evans",
        "--email", "evans@example.com"
    ])

    cli.main([
        "update-user",
        "--user-id", "1",
        "--name", "Evans Mutai"
    ])

    cli.main(["list-users"])

    output = capsys.readouterr().out

    assert "Evans Mutai" in output
