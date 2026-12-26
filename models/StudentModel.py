

from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str = Field( min_length=3, max_length=20)
    age: int = Field(default = 15, ge=3, le=18)
    grade: str 
    email: str | None = None
    phno: str | None 

