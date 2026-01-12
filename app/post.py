# post.py
from typing import List, Dict, Any
from .storage import get_posts, add_post

ADMIN_ROLE = "ADMIN"

def create_post(title: str, content: str, user_role: str) -> str:
    if user_role != ADMIN_ROLE:
        return "Permission denied"
    post = {"title": title, "content": content}
    add_post(post)
    return "Post created"

def list_posts() -> List[Dict[str, Any]]:
    return get_posts()
