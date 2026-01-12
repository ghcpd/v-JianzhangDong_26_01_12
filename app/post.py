# post.py
"""Post management: posts are stored via `app.storage`."""
from __future__ import annotations

from typing import Dict, List

from app import storage
from app.user import get_role


def create_post(username: str, title: str, content: str) -> bool:
    """Create a post authored by `username` only if they are ADMIN.

    Returns True if created, False if permission denied or user not found.
    """
    role = get_role(username)
    if role != "ADMIN":
        return False
    post = {"author": username, "title": title, "content": content}
    storage.save_post(post)
    return True


def list_posts() -> List[Dict[str, str]]:
    return storage.list_posts()
