from flask import Flask, request, jsonify, render_template
from bson.objectid import ObjectId
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb+srv://prast766:tamajelek@datasiswa.qaft0qc.mongodb.net/?appName=DataSiswa")  # Sesuai docker-compose
db = client["school"]
students = db["students"]

def serialize_student(student):
    return {
        "_id": str(student["_id"]),
        "name": student.get("name", ""),
        "age": student.get("age", ""),
        "class": student.get("class", "")
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/students", methods=["GET"])
def get_students():
    all_students = list(students.find())
    return jsonify([serialize_student(s) for s in all_students])

@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json()
    if not data or not data.get("name") or not data.get("age") or not data.get("class"):
        return jsonify({"error": "Missing fields"}), 400
    result = students.insert_one({
        "name": data["name"],
        "age": int(data["age"]),
        "class": data["class"]
    })
    return jsonify({"_id": str(result.inserted_id)}), 201

@app.route("/students/<id>", methods=["PUT"])
def update_student(id):
    data = request.get_json()
    students.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "name": data["name"],
            "age": int(data["age"]),
            "class": data["class"]
        }}
    )
    return jsonify({"status": "updated"})

@app.route("/students/<id>", methods=["DELETE"])
def delete_student(id):
    students.delete_one({"_id": ObjectId(id)})
    return jsonify({"status": "deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
