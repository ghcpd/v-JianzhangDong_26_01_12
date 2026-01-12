from app import storage


def setup_function():
    storage._reset_for_tests()


def test_save_and_get_user():
    storage.save_user("u1", {"password_hash": "h", "salt": "s", "role": "USER"})
    u = storage.get_user("u1")
    assert u is not None
    assert u["role"] == "USER"


def test_save_and_list_posts():
    storage.save_post({"title": "t1"})
    storage.save_post({"title": "t2"})
    ps = storage.list_posts()
    assert len(ps) == 2