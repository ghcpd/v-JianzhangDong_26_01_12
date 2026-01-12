# user.py
from typing import Dict
from app.storage import save_user, get_user

users_db: Dict[str, str] = {}  # username -> hashed_password (DEPRECATED: Use storage module)

def register_user(username: str, password: str) -> bool:
    """Register a new user.
    
    Args:
        username: Username to register
        password: Password (should be hashed before storing)
        
    Returns:
        True if registration successful, False if user already exists
    """
    if username in users_db:
        return False
    # TODO: Hash password using bcrypt or argon2
    users_db[username] = password
    save_user(username, {"username": username, "password": password})
    return True

def login_user(username: str, password: str) -> bool:
    """Login a user.
    
    Args:
        username: Username to login
        password: Password to verify
        
    Returns:
        True if login successful, False otherwise
    """
    if username not in users_db:
        return False
    # TODO: Compare with hashed password
    if users_db[username] != password:
        return False
    return True
