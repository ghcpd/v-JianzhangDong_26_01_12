import pytest

from app import user


def setup_function():
    user._clear_for_tests()


def test_register_and_login_success():
    assert user.register_user("alice", "s3cret") is True
    assert user.login_user("alice", "s3cret") is True


def test_register_duplicate():
    assert user.register_user("bob", "pw") is True
    assert user.register_user("bob", "pw2") is False


def test_password_not_stored_plaintext():
    user.register_user("carol", "hunter2")
    store = user._get_raw_store()
    assert store["carol"].pw_hash != "hunter2"


def test_get_user_role_defaults_to_user():
    user.register_user("dave", "pw")
    assert user.get_user_role("dave") == "USER"


def test_register_validation():
    with pytest.raises(ValueError):
        user.register_user("", "")
