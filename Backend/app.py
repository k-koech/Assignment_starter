from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# -----------------------
# CLASS MODEL
# -----------------------
class Student:
    def __init__(self, id, name, course=None):
        self.id = id
        self.name = name
        self.course = course

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "course": self.course
        }

# -----------------------
# DATA STORAGE
# -----------------------
students = [
    Student(1, "Akida Mwaura", "Software Development"),
    Student(2, "Mike John", "Cyber Security")
]

# -----------------------
# GET ALL STUDENTS
# -----------------------
@app.route('/students', methods=['GET'])
def fetch_students():
    return jsonify([s.to_dict() for s in students])

# -----------------------
# GET ONE STUDENT
# -----------------------
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    student = next((s for s in students if s.id == id), None)

    if student:
        return jsonify(student.to_dict())

    return jsonify({"error": "Student not found"}), 404

# -----------------------
# CREATE STUDENT
# -----------------------
@app.route('/students', methods=['POST'])
def create_student():
    data = request.json

    new_id = students[-1].id + 1 if students else 1

    new_student = Student(
        id=new_id,
        name=data["name"],
        course=data["course"]
    )

    students.append(new_student)
    return jsonify(new_student.to_dict()), 201

# -----------------------
# UPDATE STUDENT
# -----------------------
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    data = request.json

    student = next((s for s in students if s.id == id), None)

    if not student:
        return jsonify({"error": "Student not found"}), 404

    student.name = data.get("name", student.name)
    student.course = data.get("course", student.course)

    return jsonify(student.to_dict())

# -----------------------
# DELETE STUDENT
# -----------------------
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    global students
    students = [s for s in students if s.id != id]

    return jsonify({"message": "Student deleted"})

# -----------------------
# RUN SERVER
# -----------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)