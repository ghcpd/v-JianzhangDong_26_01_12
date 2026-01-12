import pytest
from app import user


def setup_function():
    # clear in-memory user db between tests
    user.users_db.clear()


def test_register_and_login_success():
    assert user.register_user("alice", "s3curePass!") is True
    assert user.login_user("alice", "s3curePass!") is True


def test_register_duplicate():
    assert user.register_user("bob", "password12") is True
    assert user.register_user("bob", "password12") is False


def test_register_invalid_password():
    with pytest.raises(ValueError):
        user.register_user("carl", "short")


def test_login_wrong_password_returns_false():
    user.register_user("dave", "longenough")
    assert user.login_user("dave", "wrong") is False


def test_get_user_role():
    user.register_user("eve", "password123", role=user.ADMIN_ROLE)
    assert user.get_user_role("eve") == user.ADMIN_ROLE
