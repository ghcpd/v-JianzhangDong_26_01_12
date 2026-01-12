from app import storage


def setup_function():
    storage._clear_for_tests()


def test_save_and_list_post():
    post = {"id": 1, "title": "x", "content": "y", "author": "a"}
    storage.save_post(1, post)
    lst = storage.list_posts()
    assert lst == [post]
