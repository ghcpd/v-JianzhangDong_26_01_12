# app/main.py
from app.user import UserStore
from app.post import PostStore, Role

def main() -> None:
    users = UserStore()
    posts = PostStore()
    for i in range(10):
        username = f'user{i}'
        users.register_user(username, 'Password!23')
        users.login_user(username, 'Password!23')
    created = posts.create_post('Hello World', 'This is the first post', Role.ADMIN)
    print(created)

if __name__ == '__main__':
    main()
