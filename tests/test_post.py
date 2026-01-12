import pytest

from app import user, post, storage


def setup_function():
    user._clear_for_tests()
    storage._clear_for_tests()


def test_admin_can_create_post():
    assert user.register_user("admin", "pw", role="ADMIN") is True
    p = post.create_post("t", "c", "admin")
    assert p["title"] == "t"
    assert p["author"] == "admin"


def test_non_admin_cannot_create_post():
    user.register_user("joe", "pw")
    with pytest.raises(PermissionError):
        post.create_post("t", "c", "joe")


def test_list_posts_is_consistent():
    user.register_user("admin", "pw", role="ADMIN")
    post.create_post("t1", "c1", "admin")
    post.create_post("t2", "c2", "admin")
    lst = post.list_posts()
    assert isinstance(lst, list)
    assert len(lst) == 2
