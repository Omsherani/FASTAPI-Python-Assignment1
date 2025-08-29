from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List, Optional

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    gender: str
    email: str

students: List[dict] = []
student_id_counter = 1


@app.get("/students")
def get_students():
    return {"students": students}


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")


@app.post("/students")
def add_student(student: Student):
    global student_id_counter
    new_student = student.dict()
    new_student["id"] = student_id_counter
    students.append(new_student)
    student_id_counter += 1
    return {"message": "Student added successfully", "student": new_student}


@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for student in students:
        if student["id"] == student_id:
            student.update(updated_student.dict())
            return {"message": "Student updated successfully", "student": student}
    raise HTTPException(status_code=404, detail="Student not found")


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")






















