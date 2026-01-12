from typing import Dict, List, Any
from .utils import load_data, save_data

data_store: Dict[str, Any] = load_data()

def get_users() -> Dict[str, str]:
    return data_store["users"]

def add_user(username: str, password_hash: str):
    data_store["users"][username] = password_hash
    save_data(data_store)

def get_posts() -> List[Dict[str, Any]]:
    return data_store["posts"]

def add_post(post: Dict[str, Any]):
    data_store["posts"].append(post)
    save_data(data_store)
