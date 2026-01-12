# main.py
"""Small demo runner for the app package."""
from app.user import UserStore
from app.post import PostService
from app.storage import Storage


def main() -> None:
    store = UserStore()
    post_service = PostService(Storage())

    for i in range(3):
        username = f"user{i}"
        store.register_user(username, "password123")
        assert store.login_user(username, "password123")

    post_service.create_post("Hello World", "This is the first post", "ADMIN")
    print(post_service.list_posts())


if __name__ == "__main__":
    main()
