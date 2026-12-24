from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from mockdata import students


app = FastAPI()

class Student(BaseModel):
    name: str = Field( min_length=3, max_length=20)
    age: int = Field(default = 15, ge=3, le=18)
    grade: str 
    email: str | None = None
    phno: str | None 



@app.get("/")
def home():
    return {"message" : "Hello"}

@app.get("/greet")
def greet(name:str, age: int= 20):
    return {"message" : f"Hello {name}, you are {age}!"}

@app.get("/students", response_model=list[Student])
def get_students():
    return students

@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    student = next(
        (s for s in students if s['id'] == student_id),
        None 
    )
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return student

@app.post("/students")
def create_student(student: Student):
    return {
        "message": f"New Student created",
        "student details": student
    }
    

