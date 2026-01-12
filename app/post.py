"""
Post service that uses the provided Storage instance.
"""
from dataclasses import dataclass
from typing import Any, List, Dict

@dataclass
class Post:
    title: str
    content: str

class PostService:
    def __init__(self, storage) -> None:
        self._storage = storage

    def create_post(self, title: str, content: str, user_role: str) -> None:
        if user_role != "ADMIN":
            raise PermissionError("user does not have permission to create posts")
        post = Post(title=title, content=content)
        self._storage.save_post(title, post.__dict__)

    def list_posts(self) -> List[Dict[str, Any]]:
        return self._storage.list_posts()
