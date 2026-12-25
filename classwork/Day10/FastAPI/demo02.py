from fastapi import FastAPI

app = FastAPI()

courses = [
    {"id": 1, "name": "Python Programming"},
    {"id": 2, "name": "Data Science"},
    {"id": 3, "name": "Web Development"}
]

@app.get("/courses")
def get_courses():
    return {"courses": courses}