# main.py
"""Small demo entrypoint for the example application.

This file is intentionally minimal — use the functions in `app.*` from tests or other callers.
"""
from app.user import register_user, login_user, ADMIN_ROLE
from app.post import create_post, list_posts


def main() -> None:
    # create a couple of demo users and exercise the API (kept small for tests)
    for i in range(3):
        username = f"user{i}"
        pwd = f"Secure!{i}Pass"
        ok = register_user(username, pwd)
        assert ok is True or ok is False
        assert login_user(username, pwd) is True

    # create an admin post
    admin_username = "admin"
    register_user(admin_username, "AdminPass!23", role=ADMIN_ROLE)
    post = create_post("Hello World", "This is the first post", ADMIN_ROLE, author=admin_username)
    print(post)
    print(list_posts())


if __name__ == "__main__":
    main()
