

\# ⚡ TachyonPulse

\### Zero-Overhead Production Async \& Thread Profiler



TachyonPulse is a Python performance monitoring and profiling project designed to monitor system resources, Python processes, threads, and application performance.



\## 🚀 Project Overview



TachyonPulse provides a dashboard to visualize CPU usage, memory consumption, process information, and thread activity.



\## 🛠️ Technologies Used



\- Python 3.15.2

\- FastAPI

\- Streamlit

\- Pandas

\- Uvicorn

\- psutil

\- HTML / CSS



\## 📂 Project Structure



```text

TachyonPulse/

│

├── app/

│   └── simulator.py

│

├── dashboard.py

├── monitor.py

├── process\_monitor.py

├── thread\_monitor.py

├── profiler.py

├── async\_profiler.py

├── main.py

├── requirements.txt

└── README.md

```



\## ✨ Implemented Features



\### 1. System Monitoring

\- CPU usage monitoring

\- Total system memory

\- Used memory

\- Available memory

\- Memory usage percentage



\### 2. Process Monitoring

\- Process ID

\- Process name

\- CPU usage

\- Memory consumption

\- Thread count

\- Process status



\### 3. Thread Monitoring

\- Total Python threads

\- Thread names

\- Thread IDs

\- Thread alive status

\- Daemon thread information



\### 4. Streamlit Dashboard

\- Professional dark-themed interface

\- Automatic metric refresh

\- CPU usage indicators

\- Memory usage indicators

\- Live CPU performance chart

\- Memory usage history chart

\- Process information cards

\- Thread monitoring table

\- System information display



\## 📊 Dashboard



The Streamlit dashboard provides a visual interface for monitoring system and Python process performance.



\## ▶️ Installation



Clone the repository:



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd TachyonPulse

```



Create a virtual environment:



```bash

python -m venv venv

```



Activate it on Windows:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## ▶️ Run the Application



Start the FastAPI server:



```bash

uvicorn main:app --reload

```



Start the Streamlit dashboard in another terminal:



```bash

streamlit run dashboard.py

```



Dashboard URL:



http://localhost:8501



FastAPI URL:



http://127.0.0.1:8000



API Documentation:



http://127.0.0.1:8000/docs



\## 📈 Current Development Status



\- \[x] FastAPI application setup

\- \[x] System monitoring

\- \[x] Process monitoring

\- \[x] Thread monitoring

\- \[x] Streamlit dashboard

\- \[x] CPU and memory indicators

\- \[x] Performance history charts

\- \[x] Automatic dashboard refresh

\- \[ ] Advanced async profiling

\- \[ ] Advanced thread performance analysis

\- \[ ] Flame graph visualization

\- \[ ] Production optimization



\## 🎯 Project Goal



To develop a Python performance monitoring and profiling tool that helps developers understand application resource consumption, asynchronous execution, and thread activity.



\## 👨‍💻 Developer



Bhanu Prakash



\## 📌 Project Name



TachyonPulse – Python Performance Monitoring \& Profiling Tool




---

## Week 1 � External Process Profiling

### Completed Features

1. PID Attachment Engine
   - Detects running Python processes.
   - Validates process IDs.
   - Monitors CPU, memory, and thread information.

2. Raw Stack Trace Collection
   - Integrated py-spy 0.4.4.
   - Collected live stack traces from an external Python process.
   - Saved stack output in stacks.txt.

3. Target Workload Simulator
   - Created CPU-intensive calculation workloads.
   - Tested data-processing and blocking functions.
   - Successfully executed sample.py.

4. Flamegraph Generation
   - Profiled the running sampling_target.py process.
   - Collected 3,367 samples.
   - Generated sampling_target_profile.svg.

### Technologies Used
- Python 3.15.2
- py-spy
- psutil
- Streamlit
- PowerShell

### Week 1 Status
Core PID attachment, live stack sampling, workload testing, and SVG flamegraph generation verified.

Note: The generated flamegraph is from sampling_target.py, not sample.py.

# ⚡ TachyonPulse
### Zero-Overhead Production Async & Thread Profiler

TachyonPulse is a Python performance monitoring and profiling tool designed to monitor system resources, Python processes, threads, asynchronous execution, and application performance.

## 🚀 Project Overview

TachyonPulse helps developers identify performance bottlenecks through process monitoring, async profiling, stack sampling, flamegraph visualization, and baseline-versus-current performance analysis.

## 🛠️ Technologies Used

- Python 3.15.2
- FastAPI
- Uvicorn
- Streamlit
- React
- JavaScript
- D3.js
- Pandas
- psutil
- py-spy
- HTML / CSS
- Git and GitHub

## ✨ Implemented Features

### 1. System Monitoring
- CPU usage monitoring
- Total and available memory
- Memory usage percentage
- Performance history charts
- Automatic dashboard refresh

### 2. Process Monitoring
- Process ID and name
- CPU usage
- Memory consumption
- Thread count
- Process status

### 3. Thread Monitoring
- Python thread information
- Thread IDs and names
- Thread alive status
- Daemon thread information

### 4. External Process Profiling
- PID attachment engine
- Python process detection
- External process monitoring
- py-spy stack sampling
- SVG flamegraph generation

### 5. Async Profiling
- Async-aware stack walking
- Async task stack reporting
- Event-loop blocking detection
- Runtime blocking detection
- External process blocking detection
- Function-level blocking detection

### 6. Flamegraph Visualization
- React frontend
- D3.js visualization
- Function call hierarchy
- Differential flamegraph
- Baseline and current profile comparison

### 7. Performance Analysis
- Baseline profiler
- Current profiler
- Performance comparison
- Function-level comparison
- Performance regression analysis
- Significant regression and improvement detection

### 8. Report Validation
- Baseline profile validation
- Current profile validation
- Performance comparison validation
- Differential flamegraph validation
- Regression analysis validation
- Automated JSON report validation

## 📂 Project Structure

```text
TachyonPulse/
├── dashboard.py
├── main.py
├── monitor.py
├── process_monitor.py
├── thread_monitor.py
├── baseline_profiler.py
├── current_profiler.py
├── performance_comparison.py
├── differential_flamegraph.py
├── regression_analyzer.py
├── report_validator.py
├── execution_profiler.py
├── async_profiler.py
├── function_profiler.py
├── pid_attach.py
├── sample.py
├── baseline_profile.json
├── current_profile.json
├── performance_comparison.json
├── differential_flamegraph_data.json
├── regression_analysis.json
├── frontend/
├── requirements.txt
└── README.md
```

*This is a representative structure; additional existing project files are not listed.*

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/Bhanu1243/T
## Project Progress

| Infotact Phase | Status |
|---|---|
| Week 1 – PID Attachment Engine & Workload Simulator | ✅ Completed |
| Week 2 – Async-Aware Profiling & Flamegraph | ✅ Completed |
| Week 3 – Performance Comparison & Regression Analysis | ✅ Completed |
| Week 4 | 🔄 Upcoming |

**Overall Progress: Weeks 1–3 Completed**

All completed work is committed and pushed to the GitHub repository.