@'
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
Created a CLI interface for running profiling functionality.

## Installation

Clone the repository:

```bash
## Daily Progress – 17 December 2026

### CPU and Memory Monitoring

Implemented CPU and Memory Monitoring for the TachyonPulse project.

**Completed Tasks:**
- Created `monitor.py` using the `psutil` Python library.
- Implemented CPU usage monitoring.
- Implemented total, used, and available memory monitoring.
- Implemented memory usage percentage.
- Integrated `monitor.py` with the FastAPI application.
- Added the `/monitor` API endpoint.
- Successfully tested the endpoint using a web browser.
- Pushed the changes to the GitHub `main` branch.

**API Endpoint:**
`http://127.0.0.1:8000/monitor`

**Sample Output:**
- CPU Usage: 19.6%
- Total Memory: 15.69 GB
- Used Memory: 11.60 GB
- Available Memory: 4.09 GB
- Memory Usage: 73.9%

**Status:** Completed and tested successfully.
## Daily Progress – 17 December 2026

### CPU and Memory Monitoring Implementation

Today, I successfully implemented CPU and Memory Monitoring in TachyonPulse.

- Created a separate `monitor.py` module.
- Used the Python `psutil` library.
- Implemented CPU usage monitoring.
- Implemented RAM usage monitoring.
- Collected total, used, and available memory.
- Integrated monitoring with the FastAPI application.
- Added the `/monitor` REST API endpoint.
- Tested the endpoint successfully using a browser.
- Verified CPU and memory metrics in JSON format.
- Updated the project documentation.

**Status:** CPU and Memory Monitoring completed and tested successfully.
## Daily Progress – 17 December 2026

### Thread Monitoring
- Created `thread_monitor.py`.
- Implemented active thread count monitoring.
- Collected thread name, ID, status, and daemon information.
- Integrated thread monitoring with FastAPI.
- Added and tested the `/threads` API endpoint.

### Process Monitoring
- Created `process_monitor.py` using psutil.
- Implemented process ID and process name monitoring.
- Collected CPU usage and memory consumption.
- Added thread count and process status information.
- Integrated process monitoring with FastAPI.
- Added and tested the `/process` API endpoint.

### Testing
- Successfully tested both APIs in the browser.
- Verified JSON responses.
- Updated project source code.

**Status:** Thread and Process Monitoring completed and tested successfully.