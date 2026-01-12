import pytest
from app.post import PostStore, Role


def test_create_and_list_posts():
    ps = PostStore()
    post = ps.create_post('T', 'C', Role.ADMIN)
    assert post.id == 1
    assert post.title == 'T'
    assert len(ps.list_posts()) == 1


def test_permission_denied():
    ps = PostStore()
    with pytest.raises(PermissionError):
        ps.create_post('t', 'c', Role.USER)
