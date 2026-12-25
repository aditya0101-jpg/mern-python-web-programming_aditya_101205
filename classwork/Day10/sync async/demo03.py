import asyncio
from fastapi import FastAPI

app = FastAPI()


async def get_courses():
    print("Fetching courses...")
    await asyncio.sleep(3)
    return ["Python", "ReactJS", "MySQL"]


@app.get("/courses")
async def courses_endpoint():
    return await get_courses()