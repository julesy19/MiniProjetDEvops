import os
from flask import Flask, request, jsonify

app = Flask(__name__)

todos = []

@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json()
    todo = {"id": len(todos) + 1, "title": data.get("title", "")}
    todos.append(todo)
    return jsonify(todo), 201

@app.route("/")
def home():
    return "Mini TODO API is running 🚀"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)



