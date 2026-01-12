from app.user import UserStore
from app.storage import Storage
from app.post import PostService


def test_integration_flow():
    users = UserStore()
    storage = Storage()
    posts = PostService(storage)
    assert users.register_user("bob", "pwd")
    assert users.login_user("bob", "pwd")
    posts.create_post("Welcome", "Hi", "ADMIN")
    assert storage.list_posts()