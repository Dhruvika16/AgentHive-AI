from database.db import load_db, save_db

def mark_task_complete(task_id):
    db = load_db()

    # Check if we actually have tasks generated
    if not db["tasks"]:
        return {"error": "No tasks have been generated yet. Please set a goal first."}

    # Task IDs are strings in our JSON status dictionary
    str_id = str(task_id)

    if str_id not in db["status"]:
        return {"error": f"Task ID {task_id} not found in the current plan."}

    db["status"][str_id] = "completed"
    save_db(db)

    return {"message": f"Task {task_id} marked as completed ✅"}