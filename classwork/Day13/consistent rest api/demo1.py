import os
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import uvicorn

from database import get_connection
from utils import success, error

load_dotenv()
app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    role: str


def get_db():
    db = get_connection()
    try:
        yield db
    finally:
        db.close()


@app.get("/users")
def get_users(db=Depends(get_db)):
    try:
        # Works for PyMySQL / mysql-connector-python
        try:
            cursor = db.cursor(dictionary=True)
        except TypeError:
            import pymysql.cursors
            cursor = db.cursor(pymysql.cursors.DictCursor)

        with cursor:
            cursor.execute("SELECT id, name, email, role FROM users")
            users = cursor.fetchall()

        if users:
            return success(users)
        return error("User not found")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.post("/users")
def create_user(user: User, db=Depends(get_db)):
    try:
        with db.cursor() as cursor:
            cursor.execute(
                "INSERT INTO users (name, email, role) VALUES (%s, %s, %s)",
                (user.name, user.email, user.role),
            )
            new_id = cursor.lastrowid
        db.commit()

        return success({"id": new_id, **user.model_dump()})
    except Exception as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(exc))


if __name__ == "__main__":
    uvicorn.run(
        "demo1:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        reload=True,
    )