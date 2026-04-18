from flask import Flask, request, jsonify
from agents.goal_agent import process_goal
from agents.planner_agent import generate_tasks
from agents.tracker_agent import mark_task_complete
from agents.adjuster_agent import adjust_schedule
from database.db import load_db, save_db
from flask_cors import CORS
import os

app = Flask(__name__)
# IMPORTANT: This allows your local index.html to talk to this Cloud Run server
CORS(app) 

@app.route("/")
def home():
    return "🚀 AgentHive AI Running"

# ---------------- GOAL ----------------
@app.route("/goal", methods=["POST"])
def goal():
    data = request.get_json()
    goal_text = data.get("goal")
    
    if not goal_text:
        return jsonify({"error": "Goal is required"}), 400

    processed_goal = process_goal(goal_text)
    tasks = generate_tasks(processed_goal)

    db = load_db()
    
    # 1. Update Global Keys (Crucial for Tracker/Adjuster)
    db["tasks"] = tasks
    db["status"] = {str(i): "pending" for i in range(len(tasks))}
    
    # 2. Update User History
    user = data.get("user", "default_user")
    if user not in db["users"]: db["users"][user] = []
    db["users"][user].append({"goal": processed_goal, "tasks": tasks})

    save_db(db)
    return jsonify({"goal": processed_goal, "plan": tasks})
# ---------------- COMPLETE ----------------
@app.route("/complete", methods=["POST"])
def complete():
    data = request.get_json()
    task_id = data.get("task_id")

    if task_id is None:
        return jsonify({"error": "task_id required"}), 400

    return jsonify(mark_task_complete(task_id))

# ---------------- ADJUST ----------------
@app.route("/adjust", methods=["GET"])
def adjust():
    # Calling the Adjuster Agent
    result = adjust_schedule()
    # If index.html expects 'adjusted_plan', ensure we return that key
    return jsonify({"adjusted_plan": result})

if __name__ == "__main__":
    # Cloud Run dynamic port binding
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)