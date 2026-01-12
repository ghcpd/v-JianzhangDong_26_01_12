"""
Simple in-memory storage with a small API.
"""
from typing import Dict, Any, List

class Storage:
    def __init__(self) -> None:
        self._users: Dict[str, Any] = {}
        self._posts: List[Dict[str, Any]] = []

    def save_user(self, user_id: str, user_data: Any) -> None:
        self._users[user_id] = user_data

    def get_user(self, user_id: str):
        return self._users.get(user_id)

    def save_post(self, post_id: str, post_data: Any) -> None:
        self._posts.append({post_id: post_data})

    def list_posts(self):
        return list(self._posts)
