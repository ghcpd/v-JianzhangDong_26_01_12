"""In-memory storage used by the example application.

This module intentionally keeps a very small, test-friendly interface so unit
code can reset state between runs.
"""
from typing import Dict, List, Optional


_data_store: Dict[str, object] = {
    "users": {},  # username -> user data
    "posts": []   # list of post dicts with an `id` field
}

_next_post_id = 1


def save_user(user_id: str, user_data: Dict) -> None:
    _data_store["users"][user_id] = user_data


def get_user(user_id: str) -> Optional[Dict]:
    return _data_store["users"].get(user_id)


def save_post(post_data: Dict) -> int:
    """Save a post and return its numeric id."""
    global _next_post_id
    post = dict(post_data)
    post_id = _next_post_id
    post["id"] = post_id
    _data_store["posts"].append(post)
    _next_post_id += 1
    return post_id


def get_posts() -> List[Dict]:
    return list(_data_store["posts"])


def reset_store() -> None:
    """Reset the in-memory store (useful for tests)."""
    global _next_post_id
    _data_store["users"].clear()
    _data_store["posts"].clear()
    _next_post_id = 1
