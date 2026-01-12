# post.py
from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import List
import uuid

from app.user import ADMIN_ROLE


@dataclass
class Post:
    id: str
    title: str
    content: str
    created_at: str
    author: str | None = None

    def to_dict(self) -> dict:
        return asdict(self)


_posts: List[Post] = []


def _next_id() -> str:
    return uuid.uuid4().hex


def create_post(title: str, content: str, user_role: str, author: str | None = None) -> dict:
    """Create a post. Raises PermissionError if the user_role lacks permission."""
    if user_role != ADMIN_ROLE:
        raise PermissionError("user lacks permission to create posts")
    post = Post(id=_next_id(), title=title, content=content, created_at=datetime.now(timezone.utc).isoformat(), author=author)
    _posts.append(post)
    return post.to_dict()


def list_posts() -> List[dict]:
    # return serializable copies to avoid leaking internal objects
    return [p.to_dict() for p in _posts]


def clear_posts() -> None:
    """Clear in-memory posts (useful for tests)."""
    _posts.clear()
