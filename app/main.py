# main.py
# lightweight entrypoint that is resilient to being executed as a package or
# as a plain script (tries both relative and absolute imports).
try:
    # when executed as a package (python -m app.main)
    from .user import register_user, login_user
    from .post import create_post, list_posts
except Exception:
    # when executed directly (python app/main.py)
    from user import register_user, login_user
    from post import create_post, list_posts


def main() -> None:
    # create some users and an admin post for a quick smoke-run
    for i in range(10):
        username = f"user{i}"
        register_user(username, "password123")
        login_user(username, "password123")

    # create an admin user and a post
    register_user("admin", "adminpass", role="ADMIN")
    post = create_post("Hello World", "This is the first post", "admin")
    print(post)
    print(list_posts())


if __name__ == "__main__":
    main()
