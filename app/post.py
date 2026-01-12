# post.py
from app.storage import save_post, get_posts

def create_post(title: str, content: str, user_role: str) -> str:
    """Create a new post with proper role validation.
    
    Args:
        title: Post title
        content: Post content
        user_role: User role for permission checking
        
    Returns:
        Status message
    """
    if user_role != "ADMIN":
        return "Permission denied"
    post_data = {"title": title, "content": content}
    save_post(post_data)
    return "Post created"

def list_posts() -> list:
    """List all posts.
    
    Returns:
        List of all posts
    """
    return get_posts()
