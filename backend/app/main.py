import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

from app.api import auth
from app.api.routes import files
from app.api.routes import jobs
from app.db import init_db

app = FastAPI(title="PrintSmart Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    init_db()

app.include_router(auth.router, prefix="/auth", tags=["auth"]) 
app.include_router(files.router, prefix="/files", tags=["files"])
app.include_router(jobs.router, prefix="/jobs", tags=["jobs"]) 

@app.get("/")
async def root():
    return {"status": "ok", "service": "printsmart-backend"}

@app.get("/redis-test")
async def redis_test():
    try:
        import redis
        r = redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379/0"))
        r.ping()
        return {"redis": "connected"}
    except Exception as e:
        return {"redis": "error", "message": str(e)}