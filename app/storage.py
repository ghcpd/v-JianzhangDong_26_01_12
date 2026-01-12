"""A very small, thread-safe in-memory storage used by the example app.

The schema is intentionally simple and consistent: users -> dict, posts -> list
of post dicts. Helper functions make the shape explicit for callers and tests.
"""
from typing import Dict, List, Any
import threading

_data: Dict[str, Any] = {"users": {}, "posts": []}
_lock = threading.Lock()


def save_user(user_id: str, user_data: Dict[str, object]) -> None:
    with _lock:
        _data["users"][user_id] = user_data


def get_user(user_id: str):
    with _lock:
        return _data["users"].get(user_id)


def save_post(post_id: int, post_data: Dict[str, object]) -> None:
    """Append a post dict. The caller is responsible for assigning `id`."""
    with _lock:
        _data["posts"].append(post_data)


def list_posts() -> List[Dict[str, object]]:
    with _lock:
        return list(_data["posts"])  # return a shallow copy


def _clear_for_tests() -> None:
    with _lock:
        _data["users"].clear()
        _data["posts"].clear()
