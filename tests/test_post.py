import pytest
from app import post, user, storage


def setup_function():
    # clear global state
    storage.clear_store()
    post.clear_posts()


def test_create_post_as_admin():
    user.users_db.clear()
    user.register_user("admin", "AdminPass!23", role=user.ADMIN_ROLE)
    p = post.create_post("t", "c", user.ADMIN_ROLE, author="admin")
    assert isinstance(p, dict)
    assert p["title"] == "t"
    assert "id" in p


def test_create_post_as_non_admin_raises():
    with pytest.raises(PermissionError):
        post.create_post("x", "y", "USER")


def test_list_posts_returns_copies():
    user.users_db.clear()
    user.register_user("admin2", "AdminPass!23", role=user.ADMIN_ROLE)
    p = post.create_post("t2", "c2", user.ADMIN_ROLE, author="admin2")
    lst = post.list_posts()
    assert isinstance(lst, list)
    assert any(item["id"] == p["id"] for item in lst)
    # modifying returned dict should not change internal state
    for item in lst:
        if item["id"] == p["id"]:
            item["title"] = "mutated"
    assert any(item["title"] == "t2" for item in post.list_posts())
