from fastapi import FastAPI
from app.simulator import router
from async_profiler import profile_async
from profiler import profile_function
from monitor import get_system_metrics
import asyncio
app = FastAPI(
    title="TachyonPulse",
    description="Async and Thread Profiler",
    version="1.0.0"
)
app.include_router(router)
@app.get("/")
def home():
    return {
        "project": "TachyonPulse",
        "message": "Profiler is running!",
        "status": "Success"
    }
@app.get("/profile")
def run_profile():
    return {"message": "Profiler connected successfully!"}
@app.get("/async-profile")
@profile_async
async def run_async_profile():
     return {
        "message": "Async Profiler connected successfully!"
    }  
@app.get("/monitor")
def monitor():
    return get_system_metrics()