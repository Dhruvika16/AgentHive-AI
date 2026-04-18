import json
import os

DB_FILE = "db.json"

def load_db():
    if not os.path.exists(DB_FILE):
        # Initialize with all required keys to prevent KeyErrors
        return {"users": {}, "tasks": [], "status": {}}
    try:
        with open(DB_FILE, "r") as f:
            data = json.load(f)
            # Ensure missing keys are added if file was partially created
            if "tasks" not in data: data["tasks"] = []
            if "status" not in data: data["status"] = {}
            if "users" not in data: data["users"] = {}
            return data
    except Exception:
        return {"users": {}, "tasks": [], "status": {}}

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)