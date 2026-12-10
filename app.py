from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime, timezone
import os
import json

load_dotenv(dotenv_path=os.path.join(os.getcwd(), ".env"))

app = Flask(__name__)

MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError("MONGO_URI is missing")

client = MongoClient(MONGO_URI)

db = client["todo_database"]
todo_collection = db["todo_items"]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def api():
    with open(os.path.join(BASE_DIR, "data.json"), "r") as file:
        data = json.load(file)
    return jsonify(data)


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    item_name = request.form.get("itemName")
    item_description = request.form.get("itemDescription")

    if not item_name or not item_description:
        return jsonify({"error": "Item name and description are required"}), 400

    todo = {
        "itemName": item_name,
        "itemDescription": item_description,
        "createdAt": datetime.now(timezone.utc)
    }

    result = todo_collection.insert_one(todo)

    return jsonify({
        "message": "To-Do item saved successfully",
        "inserted_id": str(result.inserted_id)
    }), 201


@app.route("/health")
def health():
    client.admin.command("ping")
    return jsonify({"database": "connected"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
