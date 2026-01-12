# storage.py
from typing import Any, Dict

# simple in-memory data store used for demos/tests. Keys are strings.
data_store: Dict[str, Dict[str, Any]] = {
    "users": {},  # username -> user-record
    "posts": {},  # post_id -> post-data
}


def save_user(user_id: str, user_data: dict) -> None:
    """Save a shallow copy of user_data under user_id."""
    data_store["users"][user_id] = dict(user_data)


def save_post(post_id: str, post_data: dict) -> None:
    """Save a post by id (overwrites existing)."""
    data_store["posts"][post_id] = dict(post_data)


def get_post(post_id: str) -> dict | None:
    return data_store["posts"].get(post_id)


def clear_store() -> None:
    data_store["users"].clear()
    data_store["posts"].clear()
