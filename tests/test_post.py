from app import storage
from app.user import register_user
from app.post import create_post, list_posts


def setup_function():
    storage._reset_for_tests()


def test_create_post_by_admin():
    register_user("admin", "pw", role="ADMIN")
    ok = create_post("admin", "T", "C")
    assert ok is True
    posts = list_posts()
    assert len(posts) == 1
    assert posts[0]["author"] == "admin"


def test_create_post_by_user_denied():
    register_user("user", "pw", role="USER")
    ok = create_post("user", "T", "C")
    assert ok is False
    assert list_posts() == []