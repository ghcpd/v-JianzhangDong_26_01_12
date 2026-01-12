# main.py
from app.user import register_user, login_user
from app.post import create_post, list_posts


def main() -> None:
    """Simple demonstration harness.

    This function registers and logs in a few users, then creates a post as an admin
    and prints the stored posts. It's intentionally lightweight — real applications
    should expose a proper CLI or web interface.
    """
    for i in range(3):
        username = f"user{i}"
        register_user(username, "password123")
        login_user(username, "password123")

    create_post("Hello World", "This is the first post", role="ADMIN")
    posts = list_posts()
    print(f"Stored posts (count={len(posts)}):")
    for p in posts:
        print(f" - {p['id']}: {p['title']}")


if __name__ == "__main__":
    main()
