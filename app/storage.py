"""Simple in-memory storage with thread-safety.

This module exposes a Storage class and a module-level convenience instance.
It is intentionally lightweight for this exercise but provides a single point
for adapting to persistent storage later.
"""
from __future__ import annotations

import threading
from typing import Dict, List, Optional


class Storage:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.users: Dict[str, Dict[str, str]] = {}
        self.posts: List[Dict[str, str]] = []

    # User operations
    def save_user(self, user_id: str, user_data: Dict[str, str]) -> None:
        with self._lock:
            self.users[user_id] = user_data

    def get_user(self, user_id: str) -> Optional[Dict[str, str]]:
        with self._lock:
            return self.users.get(user_id)

    def get_users_container(self) -> Dict[str, Dict[str, str]]:
        """Expose the underlying users container for modules that need to share references (tests, etc.)."""
        return self.users

    # Post operations
    def save_post(self, post_data: Dict[str, str]) -> int:
        """Append a post and return its index as an id."""
        with self._lock:
            self.posts.append(post_data)
            return len(self.posts) - 1

    def list_posts(self) -> List[Dict[str, str]]:
        with self._lock:
            return list(self.posts)


# Module-level instance
_storage = Storage()


def save_user(user_id: str, user_data: Dict[str, str]) -> None:
    _storage.save_user(user_id, user_data)


def get_user(user_id: str) -> Optional[Dict[str, str]]:
    return _storage.get_user(user_id)


def get_users_container() -> Dict[str, Dict[str, str]]:
    return _storage.get_users_container()


def save_post(post_data: Dict[str, str]) -> int:
    return _storage.save_post(post_data)


def list_posts() -> List[Dict[str, str]]:
    return _storage.list_posts()


def _reset_for_tests() -> None:
    """Reset internal state (intended for test setup/teardown only)."""
    with _storage._lock:
        _storage.users.clear()
        _storage.posts.clear()
