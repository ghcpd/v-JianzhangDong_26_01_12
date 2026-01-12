# app/user.py
from typing import Dict, Optional, Tuple
import os
import hashlib
import binascii
from dataclasses import dataclass

# Use PBKDF2 password hashing with per-user salt
@dataclass
class UserRecord:
    salt: str
    password_hash: str

class UserStore:
    """Simple in-memory user store with salted password hashing.
    Methods return (success, message) tuples for clarity.
    """
    def __init__(self) -> None:
        self._users: Dict[str, UserRecord] = {}

    def register_user(self, username: str, password: str) -> Tuple[bool, str]:
        if username in self._users:
            return False, "user exists"
        salt = binascii.hexlify(os.urandom(16)).decode()
        pwd_hash = _hash_password(password, salt)
        self._users[username] = UserRecord(salt=salt, password_hash=pwd_hash)
        return True, "registered"

    def login_user(self, username: str, password: str) -> Tuple[bool, str]:
        if username not in self._users:
            return False, "unknown user"
        record = self._users[username]
        if record.password_hash != _hash_password(password, record.salt):
            return False, "invalid credentials"
        return True, "ok"

def _hash_password(password: str, salt: str) -> str:
    return binascii.hexlify(hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100_000)).decode()
