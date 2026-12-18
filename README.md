# TachyonPulse
## Zero-Overhead Production Async & Thread Profiler

## Project Overview
TachyonPulse is a Python-based profiling project designed to monitor application performance, asynchronous execution, function execution time, workload simulation, and CPU profiling.

## Objectives
- Measure Python function execution time.
- Profile asynchronous functions.
- Simulate application workloads.
- Perform CPU profiling.
- Generate HTML profiling reports.
- Provide a command-line profiling interface.

## Technologies Used
- Python 3.15.2
- FastAPI
- asyncio
- Uvicorn
- cProfile
- pstats
- Git and GitHub
- Visual Studio Code

## Project Structure
- main.py – Main FastAPI application.
- async_profiler.py – Asynchronous function profiler.
- profiler.py – Function execution profiler.
- cpu_profiler.py – CPU profiling module.
- profiler_cli.py – Command-line profiling interface.
- app/simulator.py – Workload simulator.
- cpu_profile.prof – CPU profiling output.
- profile.html – HTML profiling report.

## Implemented Features

### 1. FastAPI Application
Created the FastAPI application and integrated the workload simulator using API routers.

### 2. Async Profiler
Implemented an asynchronous profiling decorator using asyncio and time.perf_counter().

### 3. Function Profiler
Implemented a function profiling decorator to measure execution time.

### 4. Workload Simulator
Created a simulator module to execute sample workloads.

### 5. CPU Profiler
Implemented CPU profiling functionality and generated profiling output.

### 6. HTML Report
Generated an HTML profiling report for analyzing CPU profiling results.

### 7. Command-Line Profiler
Created a CLI inte

TachyonPulse development is progressing with Python-based
performance monitoring and profiling features.

Current development includes FastAPI integration,
asynchronous task simulation, blocking operation testing,
CPU workload simulation, function execution-time measurement,
and process monitoring.

The project also tracks CPU usage, memory consumption,
process ID, thread count, and process status.

Future development will focus on advanced async profiling,
thread analysis, statistical sampling, and flame graph
visualization.