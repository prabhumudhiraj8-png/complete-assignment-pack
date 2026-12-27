from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="Student Performance API", version="1.0.0")

origins = [
    item.strip()
    for item in os.getenv("FRONTEND_ORIGIN", "http://localhost:5173").split(",")
    if item.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STUDENTS = [
    {"id": 1, "name": "Aarav", "course": "Data Science", "score": 88},
    {"id": 2, "name": "Diya", "course": "Computer Science", "score": 92},
    {"id": 3, "name": "Kabir", "course": "Artificial Intelligence", "score": 85},
]

@app.get("/")
def home():
    return {"message": "Student Performance API is running."}

@app.get("/students")
def students():
    return {"count": len(STUDENTS), "students": STUDENTS}

@app.get("/health")
def health():
    return {"status": "ok"}
