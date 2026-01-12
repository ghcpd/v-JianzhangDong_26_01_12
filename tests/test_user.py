from app.user import UserStore


def test_register_and_login():
    store = UserStore()
    assert store.register_user("alice", "s3cret")
    assert store.login_user("alice", "s3cret")
    assert not store.register_user("alice", "other")
    assert not store.login_user("alice", "bad")