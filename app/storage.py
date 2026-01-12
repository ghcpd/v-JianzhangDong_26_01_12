from typing import Dict, List, Any

data_store: Dict[str, Any] = {
    "users": {},
    "posts": []
}

def save_user(user_id: str, user_data: Dict[str, Any]) -> None:
    """Save user data to storage.
    
    Args:
        user_id: User identifier
        user_data: User data to save
    """
    data_store["users"][user_id] = user_data

def save_post(post_data: Dict[str, str]) -> None:
    """Save post data to storage.
    
    Args:
        post_data: Post data to save
    """
    data_store["posts"].append(post_data)

def get_posts() -> List[Dict[str, Any]]:
    """Get all posts from storage.
    
    Returns:
        List of all posts
    """
    return data_store["posts"]

def get_user(user_id: str) -> Dict[str, Any]:
    """Get user data from storage.
    
    Args:
        user_id: User identifier
        
    Returns:
        User data or None if not found
    """
    return data_store["users"].get(user_id)
