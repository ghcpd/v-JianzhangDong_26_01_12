data_store = {
    "users": {},
    "posts": []
}

def save_user(user_id, user_data):
    data_store["users"][user_id] = user_data

def save_post(post_id, post_data):
    data_store["posts"].append({post_id: post_data})
