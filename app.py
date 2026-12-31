import os

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
tasks = []  # kept in memory, so restarting the app clears it


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/api/tasks")
def list_tasks():
    return jsonify(tasks)


@app.post("/api/tasks")
def add_task():
    data = request.get_json(silent=True)
    title = data.get("title") if isinstance(data, dict) else None
    if not isinstance(title, str) or not title.strip():
        return jsonify(error="Title is required"), 400
    if len(title.strip()) < 2 or len(title.strip()) > 50:
        return jsonify(error="Title must be between 2 and 50 characters"), 400
    tasks.append(title.strip())
    return jsonify(tasks), 201


if __name__ == "__main__":
    app.run(host=os.environ.get("HOST", "127.0.0.1"), port=5000)
