"""Post APIs with simple authorization checks and consistent storage."""
from __future__ import annotations
from typing import List, Dict
import threading

from app.user import get_user_role
from app.storage import save_post, list_posts as _list_posts

_lock = threading.Lock()
_post_id_seq = 0


def create_post(title: str, content: str, username: str) -> Dict[str, object]:
    """Create a post if the user has ADMIN role. Returns the created post dict.

    Raises PermissionError for unauthorized users and ValueError for bad input.
    """
    if not title or not content:
        raise ValueError("title and content must be non-empty")

    role = get_user_role(username)
    if role != "ADMIN":
        raise PermissionError("user does not have permission to create posts")

    global _post_id_seq
    with _lock:
        _post_id_seq += 1
        post = {"id": _post_id_seq, "title": title, "content": content, "author": username}
        save_post(post_id=_post_id_seq, post_data=post)
        return post


def list_posts() -> List[Dict[str, object]]:
    """Return a copy of stored posts."""
    return _list_posts()
