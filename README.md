
# ⚡ TachyonPulse
### Zero-Overhead Production Async & Thread Profiler

TachyonPulse is a Python-based performance monitoring and profiling tool designed to monitor system resources, Python processes, threads, asynchronous execution, and application performance.

## 🚀 Project Overview

TachyonPulse helps developers identify performance bottlenecks through real-time monitoring, process profiling, async-aware stack analysis, flamegraph visualization, and baseline-versus-current performance comparison.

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
- Total, used, and available memory
- Memory usage percentage
- CPU and memory performance graphs
- Performance history
- Automatic dashboard refresh

### 2. Process Monitoring
- Process ID and process name
- CPU usage
- Memory consumption
- Thread count
- Process status
- External Python process monitoring

### 3. Thread Monitoring
- Python thread information
- Thread IDs and names
- Thread alive status
- Daemon thread information
- Thread history graphs

### 4. Async Task Monitoring
- Async task monitoring
- Async execution history
- Task execution-time charts
- Completed and pending task tracking
- Failed task tracking

### 5. Execution Profiling
- Python program execution profiling
- Execution time measurement
- CPU usage calculation
- Peak memory monitoring
- Program output and error tracking
- Execution history
- CSV report export

### 6. Function Profiling
- Function-level profiling
- Function call counting
- Self-time measurement
- Slowest function identification
- Top functions by execution time
- Function performance charts

### 7. External Process Profiling
- PID attachment engine
- Running Python process detection
- py-spy stack sampling
- Collapsed stack generation
- External process flamegraph generation
- Interactive HTML flamegraph report

### 8. Async and Blocking Detection
- Async blocking-call detection
- Runtime blocking detection
- Event-loop blocker detection
- Function-level blocking detection
- Blocking duration measurement
- Detection history and reports

### 9. Flamegraph Visualization
- React frontend
- D3.js visualization
- Function call hierarchy
- Differential flamegraph
- Baseline and current profile comparison

### 10. Performance Analysis
- Baseline profiler
- Current profiler
- Performance comparison
- Function-level comparison
- Regression analysis
- Performance improvement and regression identification
- JSON report validation

### 11. Overhead Audit
- Baseline execution-time measurement
- Profiled execution-time measurement
- Profiler overhead calculation
- Validation against the 2% overhead target

## 📂 Project Structure

```text
TachyonPulse/
├── app/
├── frontend/
├── dashboard.py
├── main.py
├── monitor.py
├── process_monitor.py
├── thread_monitor.py
├── async_profiler.py
├── execution_profiler.py
├── function_profiler.py
├── pid_attach.py
├── baseline_profiler.py
├── current_profiler.py
├── performance_comparison.py
├── differential_flamegraph.py
├── regression_analyzer.py
├── report_validator.py
├── sample.py
├── requirements.txt
└── README.md
```

*Representative structure. Additional project files and generated reports are not listed.*

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/Bhanu1243/TachyonPulse.git
cd TachyonPulse
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Start FastAPI:

```bash
uvicorn main:app --reload
```

Start Streamlit in another terminal:

```bash
streamlit run dashboard.py
```

Start the React frontend from its directory:

```bash
cd frontend
npm install
npm run dev
```

### Application URLs

- Streamlit Dashboard: http://localhost:8501
- FastAPI: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs
- React Frontend: http://localhost:5173

## 📊 Infotact Project Progress

### Week 1 – PID Attachment Engine and Workload Simulator
- PID attachment and Python process detection
- Process CPU, memory, and thread monitoring
- py-spy integration
- External process stack sampling
- Target workload simulation
- SVG flamegraph generation

**Status: Completed**

### Week 2 – Async-Aware Stack Walking and Flamegraph
- Async-aware stack reporting
- Async task stack collection
- React and D3.js flamegraph interface
- Blocking-call detection
- Runtime blocking detection
- Profiling overhead audit

**Status: Completed**

### Week 3 – Performance Comparison and Regression Analysis
- Baseline profiler
- Current profiler
- Performance comparison
- Function-level performance analysis
- Differential flamegraph data
- Regression analysis
- JSON report validation

**Status: Completed**

### Week 4 – Final Integration and Dashboard Testing

- Reviewed all 14 Streamlit dashboard pages
- Verified system metrics and process monitoring
- Verified thread monitoring
- Checked async task monitoring and task history
- Tested execution profiling with sample.py
- Tested function profiling
- Verified external process stack sampling
- Generated interactive HTML flamegraph
- Verified async blocking detection
- Verified runtime blocking detection
- Verified event-loop blocker detection
- Verified function-level blocking detection
- Checked profiler overhead against the 2% target
- Reviewed the About Project page

### Week 4 Test Results

| Test | Result |
|---|---|
| Dashboard pages reviewed | 14 / 14 |
| External process samples | 15,000 |
| Flamegraph generation | Successful |
| Async task history | Verified |
| Function profiling | 97 functions detected |
| Function calls | 50,813 |
| Function-level blocking events | 1 |
| Runtime blocking duration | 204.23 ms |
| Event-loop blocking events | 1 |
| Overhead audit | -1.22% |
| Overhead target | Below 2% |

*The -1.22% overhead is the measured result from the recorded run. Repeated measurements are recommended to assess timing variation.*

**Week 4 dashboard review: Completed**

*Final integration, documentation, and GitHub synchronization are being finalized.*

## 🎯 Project Goal

To develop a Python performance monitoring and profiling tool that helps developers understand application resource consumption, asynchronous execution, thread activity, and performance bottlenecks.

## 👨‍💻 Developer

Bhanu Prakash

## 📌 Project Name

TachyonPulse – Zero-Overhead Production Async & Thread Profiler

## Week 4 - Final Diagnostics and Reporting

### Implemented Features
- Hung Process Snapshot Engine.
- Process and thread diagnostic snapshots using psutil.
- Python stack trace capture using py-spy 0.4.4.
- Python 3.15.2 stack capture verification.
- Heartbeat-based hung-process detection.
- Duplicate alert suppression for stale heartbeat events.
- Hung Process Snapshot dashboard integration.
- HTML Performance Report generation and download.
- Report Search and Filter for JSON, CSV, HTML, TXT and log files.
- Event-Loop Blocker detection with a configurable 50 ms threshold.
- Dashboard HTML preview using Streamlit iframe.

### Validation Results
- Python source compilation successful.
- 54 JSON files validated with zero invalid files.
- Hung-process snapshot and stack capture tested.
- HTML report generation tested.
- Report search and JSON download tested.
- Event-loop blocking detection tested.
- Dashboard integration tested.

### Week 4 Outcome
Completed the major diagnostic, reporting and search features
for the TachyonPulse performance monitoring dashboard.

