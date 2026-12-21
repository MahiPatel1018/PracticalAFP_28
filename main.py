
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Practical 28 - Student API")

students = [
    {"id": 1, "name": "Riya Patel", "course": "MCA"},
    {"id": 2, "name": "Rahul Shah", "course": "MCA"},
    {"id": 3, "name": "Priya Shah", "course": "BCA"}
]

@app.get("/")
def home():
    return {"message": "FastAPI application deployed successfully!"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")
