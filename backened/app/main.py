
from fastapi import FastAPI, Depends
from app.core.config import settings
from datetime import datetime
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from sqlalchemy import text


app = FastAPI(title=settings.app_name)


@app.get("/")
async def home():
    return {"message": "welcome to the job tracker API"}


#@app.get("/health")
#async def health(db:Annotated[AsyncSession,Depends(get_db)]):
    #await db.execute(text("SELECT 1"))
    #return {"status": "ok","database":"ok","salarly":"ok"}


@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}

@app.get("/about")
async def about():
    return {"app": "job Tracker", "version": "1.0"}


# Function to get current time
async def get_time():
    return datetime.now().strftime("%H:%M:%S")


# Demo routes, only for learning Depends
@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time),"this is another note"]):
   now =await get_time()
   return {"time": now}


@app.get("/greeting")
async def greeting(
    now: Annotated[str, Depends(get_time)]
):
    return {"message": f"Hello, it is {now}"}


"""
Dependency: get_time is the dependency.
Injection: FastAPI provides the result of get_time()
to the endpoint function.
"""
