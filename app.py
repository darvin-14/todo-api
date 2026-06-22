from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Learn Flask", "completed": False},
    {"id": 2, "title": "Build API", "completed": True}
]

@app.route("/")
def home():
    return "Todo API is running!"

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "completed": False
    }

    tasks.append(new_task)

    return jsonify(new_task), 201

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = next((task for task in tasks if task["id"] == task_id), None)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    tasks.remove(task)

    return jsonify({"message": "Task deleted successfully"})
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json()

    task = next((task for task in tasks if task["id"] == task_id), None)

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    task["title"] = data.get("title", task["title"])
    task["completed"] = data.get("completed", task["completed"])

    return jsonify(task)
if __name__ == "__main__":
    app.run(debug=True)