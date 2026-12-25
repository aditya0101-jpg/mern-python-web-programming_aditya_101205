from fastapi import FastAPI
from database import get_connection

app = FastAPI()
def fetch_users(role=None):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    if role:
        cursor.execute("SELECT id, name, email, role FROM users WHERE role = %s", (role,))
    else:
        cursor.execute("SELECT id, name, email, role FROM users")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

@app.get("/users")
def get_users():
    return fetch_users()

@app.get("/admins")
def get_admins():
    return fetch_users("ADMIN")

@app.get("/staff")
def get_staff():
    return fetch_users("STAFF")

@app.get("/students")
def get_students():
    return fetch_users("STUDENT")