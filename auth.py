import hashlib
import json
import os

USER_DB = "users.json"

def load_users():
    if os.path.exists(USER_DB):
        with open(USER_DB, "r") as f:
            return json.load(f)
    return {}

def register(username, password):
    users = load_users()
    if username in users:
        return False
    # Hash passwords for secure storage [cite: 42]
    users[username] = hashlib.sha256(password.encode()).hexdigest()
    with open(USER_DB, "w") as f:
        json.dump(users, f)
    return True

def authenticate(username, password):
    users = load_users()
    hashed_attempt = hashlib.sha256(password.encode()).hexdigest()
    return users.get(username) == hashed_attempt