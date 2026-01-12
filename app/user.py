"""
User management utilities with a simple in-memory store and password hashing for tests.
"""
from __future__ import annotations
from dataclasses import dataclass
import hashlib
import secrets
from typing import Dict, Optional

@dataclass
class User:
    username: str
    salt: str
    password_hash: str

class UserStore:
    """A minimal, in-memory user store. Passwords are salted+SHA256 hashed (for demo only).

    This replaces the previous module-level mutable state and plain-text passwords.
    """
    def __init__(self) -> None:
        self._users: Dict[str, User] = {}

    def register_user(self, username: str, password: str) -> bool:
        if username in self._users:
            return False
        salt = secrets.token_hex(8)
        password_hash = hashlib.sha256((salt + password).encode("utf-8")).hexdigest()
        self._users[username] = User(username=username, salt=salt, password_hash=password_hash)
        return True

    def login_user(self, username: str, password: str) -> bool:
        user = self._users.get(username)
        if not user:
            return False
        return user.password_hash == hashlib.sha256((user.salt + password).encode("utf-8")).hexdigest()

    def clear(self) -> None:
        """Clear all users (test helper)."""
        self._users.clear()
