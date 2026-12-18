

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



