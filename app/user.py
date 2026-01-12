# user.py
from typing import Dict
import hashlib
from .storage import get_users

def register_user(username: str, password: str) -> bool:
    users = get_users()
    if username in users:
        return False
    hashed = hashlib.sha256(password.encode()).hexdigest()
    users[username] = hashed
    return True

def login_user(username: str, password: str) -> bool:
    users = get_users()
    if username not in users:
        return False
    hashed = hashlib.sha256(password.encode()).hexdigest()
    if users[username] != hashed:
        return False
    return True
