import os
import certifi
from flask import Flask, render_template, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

MONGO_URI = os.environ.get("MONGO_URI", "mongodb+srv://ykbskb_db_user:MGqJ1xFBSr5hPyeP@cluster0.h6sg461.mongodb.net/?appName=Cluster0")

ca = certifi.where()

try:
    client = MongoClient(MONGO_URI, tlsCAFile=ca)
    db = client['my_database']
    collection = db['users']
    client.admin.command('ping')
    print("Connected successfully to MongoDB Atlas!")
except Exception as e:
    print(f"Database connection error: {e}")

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