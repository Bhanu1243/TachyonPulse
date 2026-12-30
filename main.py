
from fastapi import FastAPI
from app.simulator import router
from async_profiler import profile_async
from profiler import profile_function
from monitor import get_system_metrics
from thread_monitor import get_thread_metrics
from process_monitor import get_process_metrics
from fastapi.middleware.cors import CORSMiddleware

import asyncio
import csv
import json
from pathlib import Path

app = FastAPI(
    title="TachyonPulse",
    description="Async and Thread Profiler",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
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


@app.get("/threads")
def threads():
    return get_thread_metrics()


@app.get("/process")
def process():
    return get_process_metrics()


# React + D3 Flamegraph Data API
@app.get("/flamegraph-data")
def flamegraph_data():

    report_path = Path(__file__).parent / "function_profile_report.csv"

    if not report_path.exists():
        return {
            "status": "error",
            "message": "Profiling report not found",
            "data": []
        }

    functions = []

    with open(report_path, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            functions.append({
                "name": row["Function Name"],
                "file": row["File"],
                "line": int(row["Line"]),
                "calls": int(row["Calls"]),
                "total_time": float(row["Total Time (sec)"]),
                "cumulative_time": float(row["Cumulative Time (sec)"])
            })

    return {
        "status": "success",
        "count": len(functions),
        "data": functions
    }


# Nested Function Call Hierarchy API
@app.get("/flamegraph-hierarchy")
def flamegraph_hierarchy():

    hierarchy_path = Path(__file__).parent / "function_call_hierarchy.json"

    if not hierarchy_path.exists():
        return {
            "status": "error",
            "message": "Function hierarchy report not found"
        }

    with open(hierarchy_path, "r", encoding="utf-8") as file:
        hierarchy = json.load(file)

    return hierarchy
# Differential Flamegraph API
@app.get("/differential-flamegraph")
def differential_flamegraph():

    report_path = Path(__file__).parent / "differential_flamegraph_data.json"

    if not report_path.exists():
        return {
            "status": "error",
            "message": "Differential report not found. Run differential_flamegraph.py first."
        }

    with open(report_path, "r", encoding="utf-8") as file:
        report = json.load(file)

    return report
