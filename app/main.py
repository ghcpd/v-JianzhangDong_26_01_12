# main.py
from user import register_user, login_user
from post import create_post, list_posts

def main():
    for i in range(10):
        username = f"user{i}"
        register_user(username, "password123")
        login_user(username, "password123")
    
    print(create_post("Hello World", "This is the first post", "ADMIN"))
    print(list_posts())

if __name__ == "__main__":
    main()
