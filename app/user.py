# user.py
from typing import Dict

users_db: Dict[str, str] = {}  # username -> password

def register_user(username: str, password: str):
    if username in users_db:
        return False
    users_db[username] = password
    return True

def login_user(username: str, password: str):
    if username not in users_db:
        return False
    if users_db[username] != password:
        return False
    return True
