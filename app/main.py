# main.py
import sys
from app.user import register_user, login_user
from app.post import create_post, list_posts

def main() -> None:
    """Main application entry point."""
    for i in range(10):
        username = f"user{i}"
        register_user(username, "password123")
        login_user(username, "password123")
    
    print(create_post("Hello World", "This is the first post", "ADMIN"))
    print(list_posts())

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)
