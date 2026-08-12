import os
import json
import certifi
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

MONGO_URI = os.environ.get("MONGO_URI", "mongodb+srv://ykbskb_db_user:MGqJ1xFBSm... @cluster...")

ca = certifi.where()

try:
    client = MongoClient(MONGO_URI, tlsCAFile=ca)
    db = client['my_database']
    collection = db['users']
    client.admin.command('ping')
    print("Connected successfully to MongoDB Atlas!")
except Exception as e:
    print(f"Database connection error: {e}")

# ==========================================
# Task 1: /api Route (Reads from data.json)
# ==========================================
@app.route('/api', methods=['GET'])
def get_api_data():
    try:
        # Get absolute path to prevent FileNotFoundError
        json_path = os.path.join(app.root_path, 'data.json')
        with open(json_path, 'r') as file:
            data = json.load(file)
        return jsonify(data), 200
    except FileNotFoundError:
        return jsonify({"error": "data.json file nahi mili"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "JSON file format invalid hai"}), 500


# ==========================================
# Task 2: MongoDB Form Routes
# ==========================================
@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')

        if not name or not email:
            return jsonify({"status": "error", "message": "All fields are required!"}), 400

        collection.insert_one({"name": name, "email": email})
        return jsonify({"status": "success", "redirect_url": "/success"}), 200

    except Exception as e:
        return jsonify({"status": "error", "message": f"Database Error: {str(e)}"}), 500

@app.route('/success', methods=['GET'])
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True, port=5001)