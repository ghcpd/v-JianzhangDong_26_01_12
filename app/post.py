# app/post.py
from dataclasses import dataclass, asdict
from typing import List
from enum import Enum

class Role(Enum):
    ADMIN = 'ADMIN'
    USER = 'USER'

@dataclass
class Post:
    id: int
    title: str
    content: str

class PostStore:
    def __init__(self) -> None:
        self._posts: List[Post] = []
        self._next_id = 1

    def create_post(self, title: str, content: str, user_role: Role) -> Post:
        if user_role != Role.ADMIN:
            raise PermissionError('admin role required')
        post = Post(id=self._next_id, title=title, content=content)
        self._posts.append(post)
        self._next_id += 1
        return post

    def list_posts(self) -> List[Post]:
        return list(self._posts)
