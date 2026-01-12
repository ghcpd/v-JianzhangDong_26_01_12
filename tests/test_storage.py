from app.storage import Storage


def test_storage_user_and_post():
    s = Storage()
    s.save_user('u1', {'name': 'u1'})
    assert 'u1' in s.users
    s.save_post({'title': 'p1'})
    assert len(s.posts) == 1
