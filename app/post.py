# post.py
from typing import Dict, List

from app import storage


ADMIN_ROLE = "ADMIN"


def create_post(title: str, content: str, role: str = "USER") -> Dict:
    """Create a post and persist it via the storage layer.

    The function validates basic inputs and requires the caller to have the
    ADMIN role. Returns the saved post dictionary including an `id`.
    """
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title must be a non-empty string")
    if not isinstance(content, str):
        raise ValueError("content must be a string")

    if role != ADMIN_ROLE:
        raise PermissionError("permission denied: admin role required")

    post = {"title": title.strip(), "content": content}
    post_id = storage.save_post(post)
    post["id"] = post_id
    return post


def list_posts() -> List[Dict]:
    """Return all stored posts."""
    return storage.get_posts()
