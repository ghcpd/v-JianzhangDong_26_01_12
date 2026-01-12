# app/storage.py
from typing import Dict, Any, List

class Storage:
    """Simple in-memory typed storage to avoid inconsistent structures.
    This is a stand-in for persistent storage for tests.
    """
    def __init__(self) -> None:
        self.users: Dict[str, Dict[str, Any]] = {}
        self.posts: List[Dict[str, Any]] = []

    def save_user(self, user_id: str, user_data: Dict[str, Any]) -> None:
        self.users[user_id] = dict(user_data)

    def save_post(self, post_data: Dict[str, Any]) -> None:
        self.posts.append(dict(post_data))
