from database.db import load_db

def generate_feedback(priority):
    if priority == "High":
        return "Complete this first — high impact."
    elif priority == "Medium":
        return "Stay consistent."
    else:
        return "Optional but useful."

def adjust_schedule():
    db = load_db()

    tasks = db.get("tasks", [])
    status = db.get("status", {})

    if not tasks:
        return {"message": "No tasks found. Generate a plan first."}

    pending = []

    for i, task in enumerate(tasks):
        if status.get(str(i)) != "completed":
            pending.append({
                "day": f"Day {i+1}",
                "task": task.get("task", "No task"),
                "priority": task.get("priority", "Medium"),
                "suggestion": generate_feedback(task.get("priority", "Medium"))
            })

    if not pending:
        return {"message": "All tasks completed 🎉"}

    return {"adjusted_plan": pending}