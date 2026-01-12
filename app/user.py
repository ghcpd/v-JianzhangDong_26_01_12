# user.py
"""User management: registration and authentication with secure password hashing.

This module uses the application storage layer (`app.storage`) to persist user records.
Each user record contains a password hash, a salt (hex), and a role ("USER" or "ADMIN").
"""
from __future__ import annotations

import hashlib
import hmac
import os
import secrets
from typing import Dict, Optional

from app import storage

# User record shape: {"password_hash": str, "salt": str, "role": str}

users_db: Dict[str, Dict[str, str]] = storage.get_users_container()

# Parameters for PBKDF2
_ITERATIONS = 100_000
_SALT_BYTES = 16


def _hash_password(password: str, salt: bytes) -> str:
    """Hash a password with PBKDF2-HMAC-SHA256 and return hex string."""
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _ITERATIONS)
    return dk.hex()


def register_user(username: str, password: str, role: str = "USER") -> bool:
    """Register a new user. Returns True if created, False if username exists."""
    if username in users_db:
        return False
    salt = secrets.token_bytes(_SALT_BYTES)
    password_hash = _hash_password(password, salt)
    user_record = {"password_hash": password_hash, "salt": salt.hex(), "role": role}
    storage.save_user(username, user_record)
    return True


def login_user(username: str, password: str) -> bool:
    """Authenticate a user; return True for success, False otherwise."""
    user = storage.get_user(username)
    if not user:
        return False
    salt = bytes.fromhex(user["salt"])
    computed = _hash_password(password, salt)
    return hmac.compare_digest(computed, user["password_hash"])


def get_role(username: str) -> Optional[str]:
    """Return the user's role or None if user doesn't exist."""
    user = storage.get_user(username)
    if not user:
        return None
    return user.get("role")
