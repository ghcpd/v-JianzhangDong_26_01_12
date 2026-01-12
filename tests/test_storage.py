from app import storage


def setup_function():
    storage.clear_store()


def test_save_and_get_post():
    storage.save_post("p1", {"title": "hello"})
    assert storage.get_post("p1")["title"] == "hello"


def test_save_user_makes_copy():
    u = {"password": "x"}
    storage.save_user("u1", u)
    u["password"] = "mutated"
    assert storage.data_store["users"]["u1"]["password"] == "x"
