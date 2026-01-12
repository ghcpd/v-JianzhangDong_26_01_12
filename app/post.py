# post.py
posts = []

def create_post(title, content, user_role):
    if user_role != "ADMIN":
        return "Permission denied"
    posts.append({"title": title, "content": content})
    return "Post created"

def list_posts():
    return posts
