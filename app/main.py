# main.py
from .user import register_user, login_user
from .post import create_post, list_posts

DEFAULT_PASSWORD = "password123"
ADMIN_ROLE = "ADMIN"

def main():
    try:
        for i in range(10):
            username = f"user{i}"
            if not register_user(username, DEFAULT_PASSWORD):
                print(f"Failed to register {username}")
                continue
            if not login_user(username, DEFAULT_PASSWORD):
                print(f"Failed to login {username}")
                continue
        
        result = create_post("Hello World", "This is the first post", ADMIN_ROLE)
        print(result)
        print(list_posts())
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
