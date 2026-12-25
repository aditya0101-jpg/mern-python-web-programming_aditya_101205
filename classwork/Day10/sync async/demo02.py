import asyncio
from fastapi import FastAPI

app = FastAPI()


async def display_message():
    print("Display message...")
    await asyncio.sleep(3)
    print("Message Displayed...")


async def run_demo():
    print("Before display message...")

    task = asyncio.create_task(display_message())

    print("After display message")
    await asyncio.sleep(1)
    print("Doing other work while waiting...")

    await task


@app.get("/")
async def root():
    await run_demo()
    return {"status": "done"}