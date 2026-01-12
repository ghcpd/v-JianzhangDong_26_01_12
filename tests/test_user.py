import pytest

from app import storage
from app.user import register_user, login_user, get_role


@pytest.fixture(autouse=True)
def clear_storage():
    storage._reset_for_tests()
    yield
    storage._reset_for_tests()


def test_register_and_login():
    assert register_user("alice", "s3cret") is True
    assert register_user("alice", "s3cret") is False  # already exists
    assert login_user("alice", "s3cret") is True
    assert login_user("alice", "wrong") is False


def test_role_assignment():
    register_user("bob", "pw", role="ADMIN")
    assert get_role("bob") == "ADMIN"