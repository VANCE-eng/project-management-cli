import pytest

from models.user import User


def test_user_creation():
    """Test that a user is created correctly."""

    user = User("Evans", "evans@example.com")

    assert user.name == "Evans"
    assert user.email == "evans@example.com"
    assert user.user_id == 1


def test_user_name_validation():
    """Test that an empty user name is rejected."""

    with pytest.raises(ValueError):
        User("", "evans@example.com")


def test_user_email_validation():
    """Test that an invalid email is rejected."""

    with pytest.raises(ValueError):
        User("Evans", "invalid-email")


def test_user_collection():
    """Test that created users are stored in the collection."""

    User("Evans", "evans@example.com")
    User("Collo", "collo@example.com")

    assert len(User.get_all_users()) == 2


def test_user_name_update():
    """Test updating a user's name."""

    user = User("Evans", "evans@example.com")
    user.name = "Evans Mutai"

    assert user.name == "Evans Mutai"
