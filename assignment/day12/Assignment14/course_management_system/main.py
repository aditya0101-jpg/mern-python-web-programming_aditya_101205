from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection

app = FastAPI()

class Course(BaseModel):
    course_name: str
    duration: str
    fees: float
    category: str
    status: str

@app.get("/courses")
def get_all_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.get("/courses/active")
def get_active_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE status = %s", ("ACTIVE",))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.get("/courses/inactive")
def get_inactive_courses():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE status = %s", ("INACTIVE",))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.get("/courses/category/{category}")
def get_courses_by_category(category: str):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE category = %s", (category.upper(),))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.get("/courses/fees-less-than/{amount}")
def get_courses_fees_less_than(amount: float):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE fees < %s", (amount,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM courses WHERE id = %s", (course_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Course not found")
    return row