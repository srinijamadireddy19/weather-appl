from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from router import StudentRouter


app = FastAPI()

app.include_router(StudentRouter.router)

@app.get("/")
def home():
    return {"message" : "Hello"}


    

