from fastapi import FastAPI, Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

# In-memory storage
students = {
    1: {
        "name": "candybeans",
        "age": 22,
        "year": "year 25"
    }
}

class Student(BaseModel):
    name: str
    age: int
    year: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    year: Optional[str] = None

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/students/{student_id}")
def get_student_by_id(student_id: int = Path(..., description="The ID of the student", gt=0, lt=3)):
    if student_id in students:
        return students[student_id]
    return {"error": "Student not found"}

@app.get("/get-by-name/")
def get_student_by_name(name: Optional[str] = None):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"error": "Student not found"}

@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
    if student_id in students:
        return {"error": "Student exists"}
    
    students[student_id] = student.dict()  # store as dict
    return students[student_id]

@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"Error": "Student does not exist"}
    
    if student.name is not None:
        students[student_id]["name"] = student.name
    if student.age is not None:
        students[student_id]["age"] = student.age
    if student.year is not None:
        students[student_id]["year"] = student.year

    return students[student_id]


@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"Error": "Student does not exit"}
    
    del students[student_id]
    return {"Message": "Student deleted successfully"}