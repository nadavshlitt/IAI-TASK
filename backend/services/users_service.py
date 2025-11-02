# In-memory list of users. I was told to NOT use a db.
users_data = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
    {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
]

def get_all_users():
    return users_data

def get_user_by_id(user_id):
    for user in users_data:
        if user["id"] == user_id:
            return user
    return None

def add_user(user):
    """Add a new user with incremental ID"""
    next_id = max([u["id"] for u in users_data], default=0) + 1
    user["id"] = next_id
    users_data.append(user)
    return user

def update_user(user_id, new_data):
    user = get_user_by_id(user_id)
    if user:
        user.update(new_data)
        return user
    return None

def delete_user(user_id):
    global users_data
    user = get_user_by_id(user_id)
    if user:
        users_data = [u for u in users_data if u["id"] != user_id]
        return True
    return False
