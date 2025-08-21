from flask import Flask, request, jsonify, render_template
from flask_restful import Resource, Api
import re

app = Flask(__name__)
api = Api(app)

# In-memory "database"
students = {}
student_id_counter = 1
VALID_GRADES = {"A", "B", "C", "D"}

class StudentList(Resource):
    def get(self):
        return jsonify(students)

    def post(self):
        global student_id_counter
        data = request.get_json()

        # Validation
        if not data.get("name") or not data.get("roll") or not data.get("grade"):
            return {"error": "Missing required fields"}, 400
        if data["grade"] not in VALID_GRADES:
            return {"error": "Invalid grade. Allowed: A, B, C, D"}, 400

        student_id = student_id_counter
        students[student_id] = {
            "id": student_id,
            "name": data["name"],
            "roll": data["roll"],
            "grade": data["grade"]
        }
        student_id_counter += 1
        return students[student_id], 201

class Student(Resource):
    def get(self, student_id):
        student = students.get(student_id)
        if not student:
            return {"error": "Student not found"}, 404
        return student

    def put(self, student_id):
        data = request.get_json()
        student = students.get(student_id)

        if not student:
            return {"error": "Student not found"}, 404

        if "grade" in data and data["grade"] not in VALID_GRADES:
            return {"error": "Invalid grade. Allowed: A, B, C, D"}, 400

        student.update(data)
        return student

    def delete(self, student_id):
        if student_id not in students:
            return {"error": "Student not found"}, 404
        del students[student_id]
        return {"message": "Student deleted successfully"}, 200

api.add_resource(StudentList, "/students")
api.add_resource(Student, "/students/<int:student_id>")

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
