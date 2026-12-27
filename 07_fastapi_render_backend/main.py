from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(
    title="Student API",
    description="A simple API for the React and FastAPI deployment assignment.",
    version="1.0.0",
)

# For the standalone API exercise, allow local Vite development.
# In the integrated project, set FRONTEND_ORIGIN to the exact deployed Vercel origin.
origins = [
    origin.strip()
    for origin in os.getenv("FRONTEND_ORIGIN", "http://localhost:5173").split(",")
    if origin.strip()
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
    return {"message": "Student API is running successfully."}

@app.get("/students")
def get_students():
    return {"count": len(STUDENTS), "students": STUDENTS}

@app.get("/health")
def health():
    return {"status": "ok"}
