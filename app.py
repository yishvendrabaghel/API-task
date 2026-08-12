import os
import json
import certifi
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# ==========================================
# MongoDB Connection
# ==========================================

MONGO_URI = "mongodb+srv://ykbskb_db_user:UALgcoPfBdAwBtAO@cluster0.cjag2pm.mongodb.net/"

ca = certifi.where()

try:
    client = MongoClient(MONGO_URI, tlsCAFile=ca)

    db = client["my_database"]

    # Existing collection
    users_collection = db["users"]

    # New collection for Todo Items
    todo_collection = db["todoItems"]

    client.admin.command("ping")
    print("Connected successfully to MongoDB Atlas!")

except Exception as e:
    print(f"Database connection error: {e}")

# ==========================================
# Task 1 : Read data.json
# ==========================================

@app.route("/api", methods=["GET"])
def get_api_data():
    try:
        json_path = os.path.join(app.root_path, "data.json")

        with open(json_path, "r") as file:
            data = json.load(file)

        return jsonify(data), 200

    except FileNotFoundError:
        return jsonify({"error": "data.json file not found"}), 404

    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format"}), 500


# ==========================================
# Home Page
# ==========================================

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


# ==========================================
# Existing User Registration Route
# ==========================================

@app.route("/submit", methods=["POST"])
def submit():

    try:
        data = request.get_json()

        name = data.get("name")
        email = data.get("email")

        if not name or not email:
            return jsonify({
                "status": "error",
                "message": "All fields are required!"
            }), 400

        users_collection.insert_one({
            "name": name,
            "email": email
        })

        return jsonify({
            "status": "success",
            "redirect_url": "/success"
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Database Error: {str(e)}"
        }), 500


# ==========================================
# NEW ROUTE REQUIRED BY ASSIGNMENT
# ==========================================

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():

    try:
        data = request.get_json()

        item_name = data.get("itemName")
        item_description = data.get("itemDescription")

        if not item_name or not item_description:
            return jsonify({
                "status": "error",
                "message": "Item Name and Item Description are required."
            }), 400

        todo_collection.insert_one({
            "itemName": item_name,
            "itemDescription": item_description
        })

        return jsonify({
            "status": "success",
            "message": "Todo item saved successfully."
        }), 201

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Database Error: {str(e)}"
        }), 500


# ==========================================
# Success Page
# ==========================================

@app.route("/success", methods=["GET"])
def success():
    return render_template("success.html")


# ==========================================
# Run Application
# ==========================================

if __name__ == "__main__":
    app.run(debug=True, port=5001)