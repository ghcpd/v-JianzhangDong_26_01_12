"""User utilities (secure, typed, testable).

This module intentionally keeps an in-memory store for simplicity but
stores passwords as salted PBKDF2 hashes (not plaintext). It provides
small, well-typed APIs suitable for unit testing and easy replacement
with a persistent backend.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Optional, Tuple
import threading
import hashlib
import secrets

# In-memory user store: username -> User

@dataclass
class User:
    username: str
    pw_salt: str
    pw_hash: str
    role: str

_users: Dict[str, User] = {}
_lock = threading.Lock()

# Constants
DEFAULT_ROLE = "USER"
ADMIN_ROLE = "ADMIN"


def _hash_password(password: str, salt: Optional[str] = None) -> Tuple[str, str]:
    """Return (salt, hash) using PBKDF2-HMAC-SHA256."""
    if salt is None:
        salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000)
    return salt, dk.hex()


def register_user(username: str, password: str, role: str = DEFAULT_ROLE) -> bool:
    """Register a new user. Returns True if created, False if already exists.

    Passwords are stored as salted hashes. Username/password are validated
    for minimal sanity (non-empty).
    """
    if not username or not password:
        raise ValueError("username and password must be non-empty")

    with _lock:
        if username in _users:
            return False
        salt, pw_hash = _hash_password(password)
        _users[username] = User(username=username, pw_salt=salt, pw_hash=pw_hash, role=role)
        return True


def login_user(username: str, password: str) -> bool:
    """Validate credentials. Returns True on success, False otherwise."""
    with _lock:
        user = _users.get(username)
        if not user:
            return False
        _, pw_hash = _hash_password(password, salt=user.pw_salt)
        return secrets.compare_digest(pw_hash, user.pw_hash)


def get_user_role(username: str) -> Optional[str]:
    """Return the role for a user or None if user not found."""
    with _lock:
        u = _users.get(username)
        return u.role if u else None


# Utilities used by tests and other modules
def _get_raw_store() -> Dict[str, User]:
    """Return internal store (for testing only)."""
    return _users


def _clear_for_tests() -> None:
    """Reset in-memory state (tests only)."""
    with _lock:
        _users.clear()
