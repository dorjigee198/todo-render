from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

# Connect to SQLite database
conn = sqlite3.connect("tasks.db", check_same_thread=False)
c = conn.cursor()

# Create table if not exists
c.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT
            )""")
conn.commit()

# Serve frontend
@app.route("/")
def index():
    return send_from_directory(os.path.dirname(__file__), "index.html")

# API to get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():
    c.execute("SELECT id, text FROM tasks")
    tasks = [{"id": row[0], "text": row[1]} for row in c.fetchall()]
    return jsonify(tasks)

# API to add a task
@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()
    c.execute("INSERT INTO tasks (text) VALUES (?)", (data["text"],))
    conn.commit()
    task_id = c.lastrowid
    return jsonify({"id": task_id, "text": data["text"]})

# API to delete a task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    c.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    return jsonify({"message": "Task deleted"})

if __name__ == "__main__":
    app.run(debug=True)
