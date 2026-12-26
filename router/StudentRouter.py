from fastapi import APIRouter, Depends
from pathlib import Path
from models.StudentModel import Student
import json
from fastapi import HTTPException

router = APIRouter(prefix="/students", tags=["Students"])

Dir = Path(__file__).resolve().parent.parent
DATA_PATH = Dir / "mockdata.json"

with open(DATA_PATH, "r") as f:
    students = json.load(f)

@router.get("/", response_model=list[Student])
def get_students():
    return students


@router.get("/{student_id}", response_model=Student)
def get_student(student_id: int):
    student = next(
        (s for s in students if s['id'] == student_id),
        None 
    )
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return student


@router.post("/")
def create_student(student: Student):
    new_student = student.model_dump()
    new_id = max(s['id'] for s in students) + 1 if students else 1
    new_student['id'] = new_id
    
    with open(DATA_PATH, "w") as f:
        students.append(new_student)
        json.dump(students, f)

    return {
        "message": f"New Student created",
        "student details": student
    }