# user.py
from typing import Dict, TypedDict, Optional
import hashlib
import os
import hmac
import secrets


class _UserRecord(TypedDict):
    password: str  # stored as salt$hex
    role: str


users_db: Dict[str, _UserRecord] = {}  # username -> {password: salt$hash, role: str}


ADMIN_ROLE = "ADMIN"


def _hash_password(password: str, *, salt: Optional[bytes] = None) -> str:
    """Return a salted PBKDF2-HMAC-SHA256 hash in the form salt$hex"""
    if salt is None:
        salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return salt.hex() + "$" + dk.hex()


def _verify_password(password: str, stored: str) -> bool:
    try:
        salt_hex, key_hex = stored.split("$", 1)
    except ValueError:
        return False
    salt = bytes.fromhex(salt_hex)
    expected = bytes.fromhex(key_hex)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)
    return hmac.compare_digest(derived, expected)


def register_user(username: str, password: str, *, role: str = "USER") -> bool:
    """Register a new user.

    Returns True on success, False if the username already exists.
    Raises ValueError for invalid input.
    """
    if not username or not isinstance(username, str):
        raise ValueError("username must be a non-empty string")
    if not password or len(password) < 8:
        raise ValueError("password must be at least 8 characters")

    if username in users_db:
        return False

    users_db[username] = {"password": _hash_password(password), "role": role}
    return True


def login_user(username: str, password: str) -> bool:
    """Return True if credentials are valid, False otherwise."""
    record = users_db.get(username)
    if not record:
        return False
    return _verify_password(password, record["password"])


def get_user_role(username: str) -> Optional[str]:
    record = users_db.get(username)
    return record["role"] if record else None
