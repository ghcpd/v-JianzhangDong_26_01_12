# user.py
"""Simple user management for the example app.

Passwords are hashed with SHA-256 for this exercise (not a production-ready
approach — real applications should use a slow hash like bcrypt or Argon2).
"""
from typing import Dict
import hashlib

from app import storage


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def register_user(username: str, password: str) -> bool:
    """Register a new user. Returns False if the user already exists."""
    if not username or not isinstance(username, str):
        raise ValueError("username must be a non-empty string")
    if not password or not isinstance(password, str):
        raise ValueError("password must be a non-empty string")

    if storage.get_user(username) is not None:
        return False

    user_data: Dict[str, str] = {"password_hash": _hash_password(password)}
    storage.save_user(username, user_data)
    return True


def login_user(username: str, password: str) -> bool:
    """Return True when the provided credentials match a stored user."""
    user = storage.get_user(username)
    if user is None:
        return False
    return user.get("password_hash") == _hash_password(password)
