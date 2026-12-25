import asyncio
from fastapi import FastAPI

app = FastAPI()


@app.get("/courses/async")
async def get_courses_async():
    print("Request started: /courses/async")
    await asyncio.sleep(3)
    print("Request completed: /courses/async")
    return {"courses": ["Python", "ReactJS", "MySQL"]}