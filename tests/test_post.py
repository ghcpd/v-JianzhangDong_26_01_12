from app.storage import Storage
from app.post import PostService


def test_post_creation_and_list():
    storage = Storage()
    svc = PostService(storage)
    # non-admin cannot create posts
    try:
        svc.create_post("T", "C", "USER")
        assert False, "expected PermissionError"
    except PermissionError:
        pass
    svc.create_post("T1", "C1", "ADMIN")
    assert storage.list_posts() and storage.list_posts()[0]["T1"]