import streamlit as st
import pandas as pd
import time
import re
import asyncio
from pathlib import Path
from datetime import datetime

from monitor import get_system_metrics
from process_monitor import get_process_metrics
from thread_monitor import get_thread_metrics
from async_block_detector import analyze_file
from external_profiler_page import render_external_profiler
import subprocess
import sys
import json
from runtime_detection_history import (
    load_history as load_runtime_history,
    save_detection,
    clear_history as clear_runtime_history
)
from async_monitor import (
    run_async_monitor,
    save_history as save_async_history,
    load_history as load_async_history,
    clear_history as clear_async_history
)

from execution_profiler import profile_program
from function_page import render_function_profiler

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TachyonPulse Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
    color: white;
}

h1, h2, h3 {
    color: #00d4ff;
}

[data-testid="stMetric"] {
    background-color: #1c2333;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #293548;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "performance_history": [],
    "execution_history": [],
    "last_execution": None,
    "max_cpu": 0.0,
    "max_memory": 0.0,
    "max_threads": 0,
    "monitor_start_time": time.time()
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# HEADER
# ==========================================

st.title("⚡ TachyonPulse")

st.subheader(
    "Zero-Overhead Production Async & Thread Profiler"
)

st.caption(
    "Real-Time Performance Monitoring Dashboard"
)

st.markdown("---")


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("⚡ TachyonPulse")

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "System Metrics",
        "Process Monitor",
        "Thread Monitor",
        "Async Task Monitor",
        "Execution Profiler",
        "Function Profiler",
        "External Process Profiler",
        "Async Blocking Detector",
        "Runtime Blocking Detector",
        "Event-Loop Blocker Detector",
        "Overhead Audit",
        "Function-Level Blocking Detector",
        "About Project"
    ]
)

st.sidebar.markdown("---")

st.sidebar.subheader("Settings")

auto_refresh = st.sidebar.checkbox(
    "Enable Auto Refresh",
    value=False
)

refresh_interval = st.sidebar.selectbox(
    "Refresh Interval (seconds)",
    [5, 10, 15, 30, 60],
    index=1
)

st.sidebar.markdown("---")

st.sidebar.success("Monitoring System Active")
st.sidebar.caption("TachyonPulse v4.0")


# ==========================================
# LOAD MONITORING DATA
# ==========================================

@st.cache_data(ttl=2)
def load_metrics():

    system = get_system_metrics()
    process = get_process_metrics()
    threads = get_thread_metrics()

    return system, process, threads


try:

    system, process, threads = load_metrics()

except Exception as error:

    st.error(f"Monitoring Error: {error}")
    st.stop()


# ==========================================
# METRIC EXTRACTION
# ==========================================

def extract_number(value):

    match = re.search(
        r"-?\d+(?:\.\d+)?",
        str(value)
    )

    if match:
        return float(match.group())

    return None


def get_cpu_value():

    value = process.get(
        "CPU Usage",
        system.get("CPU Usage", "0%")
    )

    return extract_number(value)


def get_memory_value():

    value = process.get("Memory Usage")

    if value is not None:

        number = extract_number(value)

        if number is not None:

            text_value = str(value).upper()

            if "GB" in text_value:
                return number * 1024, "MB"

            if "KB" in text_value:
                return number / 1024, "MB"

            if "MB" in text_value:
                return number, "MB"

            if "%" in text_value:
                return number, "%"

            return number, "units"

    value = system.get("Memory Usage", "0%")

    return extract_number(value), "%"


cpu_value = get_cpu_value()

memory_value, memory_unit = get_memory_value()

thread_value = extract_number(
    process.get("Thread Count", 0)
)


# ==========================================
# COLLECT PERFORMANCE DATA
# ==========================================

if (
    cpu_value is not None
    and memory_value is not None
    and thread_value is not None
):

    current_time = datetime.now()

    st.session_state.performance_history.append({

        "Time": current_time.strftime("%H:%M:%S"),
        "CPU Usage (%)": cpu_value,
        "Memory Usage": memory_value,
        "Thread Count": int(thread_value)

    })

    st.session_state.max_cpu = max(
        st.session_state.max_cpu,
        cpu_value
    )

    st.session_state.max_memory = max(
        st.session_state.max_memory,
        memory_value
    )

    st.session_state.max_threads = max(
        st.session_state.max_threads,
        int(thread_value)
    )


st.session_state.performance_history = (
    st.session_state.performance_history[-60:]
)


# ==========================================
# MONITORING DURATION
# ==========================================

elapsed = int(
    time.time() - st.session_state.monitor_start_time
)

hours, remainder = divmod(elapsed, 3600)

minutes, seconds = divmod(remainder, 60)

monitoring_duration = (
    f"{hours:02d}:{minutes:02d}:{seconds:02d}"
)


# ==========================================
# OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.header("📊 Performance Overview")

    st.success("TachyonPulse is Running")

    duration_col, reading_col = st.columns(2)

    with duration_col:

        st.metric(
            "⏱ Monitoring Duration",
            monitoring_duration
        )

    with reading_col:

        st.metric(
            "📊 Total Performance Readings",
            len(st.session_state.performance_history)
        )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "CPU Usage",
            process.get("CPU Usage", "N/A")
        )

    with col2:

        st.metric(
            "Memory Usage",
            process.get("Memory Usage", "N/A")
        )

    with col3:

        st.metric(
            "Thread Count",
            process.get("Thread Count", "N/A")
        )

    st.markdown("---")

    st.header("📈 Live Performance Graphs")

    history = st.session_state.performance_history

    if history:

        history_df = pd.DataFrame(history)

        graph1, graph2 = st.columns(2)

        with graph1:

            st.subheader("CPU Usage History")

            st.line_chart(
                history_df,
                x="Time",
                y="CPU Usage (%)",
                height=300
            )

        with graph2:

            st.subheader("Memory Usage History")

            st.line_chart(
                history_df,
                x="Time",
                y="Memory Usage",
                height=300
            )

        st.subheader("Thread Count History")

        st.line_chart(
            history_df,
            x="Time",
            y="Thread Count",
            height=300
        )

        st.caption(
            f"Total readings collected: {len(history_df)}"
        )

        st.markdown("---")

        st.subheader("📥 Export Performance Report")

        csv_data = history_df.to_csv(index=False)

        st.download_button(
            label="Download Performance Report (CSV)",
            data=csv_data,
            file_name="tachyonpulse_performance.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info("Waiting for performance readings...")

    st.markdown("---")

    st.header("🚀 Advanced Performance Analysis")

    max_col1, max_col2, max_col3 = st.columns(3)

    with max_col1:

        st.metric(
            "Maximum CPU Usage",
            f"{st.session_state.max_cpu:.2f}%"
        )

    with max_col2:

        st.metric(
            "Maximum Memory Usage",
            f"{st.session_state.max_memory:.2f} {memory_unit}"
        )

    with max_col3:

        st.metric(
            "Maximum Thread Count",
            st.session_state.max_threads
        )

    st.markdown("---")

    st.header("🖥️ System Information")

    col4, col5 = st.columns(2)

    with col4:

        st.subheader("System Metrics")
        st.json(system)

    with col5:

        st.subheader("Process Details")
        st.json(process)

    st.markdown("---")

    st.header("🧵 Thread Information")

    st.json(threads)


# ==========================================
# SYSTEM METRICS PAGE
# ==========================================

elif page == "System Metrics":

    st.header("🖥️ System Performance")

    st.json(system)

    st.markdown("---")

    st.subheader("System Resource Information")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "System CPU",
            system.get("CPU Usage", "N/A")
        )

    with col2:

        st.metric(
            "System Memory",
            system.get("Memory Usage", "N/A")
        )


# ==========================================
# PROCESS MONITOR PAGE
# ==========================================

elif page == "Process Monitor":

    st.header("⚙️ Process Monitoring")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Process CPU",
            process.get("CPU Usage", "N/A")
        )

    with col2:

        st.metric(
            "Process Memory",
            process.get("Memory Usage", "N/A")
        )

    with col3:

        st.metric(
            "Process Threads",
            process.get("Thread Count", "N/A")
        )

    st.markdown("---")

    st.subheader("Process Details")

    st.json(process)


# ==========================================
# THREAD MONITOR PAGE
# ==========================================

elif page == "Thread Monitor":

    st.header("🧵 Thread Monitoring")

    st.json(threads)

    st.subheader("Thread Count History")

    history_df = pd.DataFrame(
        st.session_state.performance_history
    )

    if not history_df.empty:

        st.line_chart(
            history_df,
            x="Time",
            y="Thread Count"
        )

    else:

        st.info("Waiting for thread readings...")


# ==========================================
# ASYNC TASK MONITOR PAGE
# ==========================================

elif page == "Async Task Monitor":

    st.header("🚀 Async Task Monitoring")

    st.write(
        "Monitor asynchronous task execution, "
        "completion status and execution time."
    )

    st.markdown("---")

    if st.button(
        "▶ Run New Async Tasks",
        use_container_width=True
    ):
        try:
            with st.spinner("Executing asynchronous tasks..."):
                results = asyncio.run(run_async_monitor())
                save_async_history(results)

            st.success(
                "Async tasks completed and saved successfully!"
            )

        except Exception as error:
            st.error(f"Async monitoring error: {error}")

    async_history = load_async_history()

    st.markdown("---")
    st.subheader("📊 Async Performance Statistics")

    if async_history:
        total = len(async_history)

        completed = sum(
            str(task.get("Status", task.get("status", ""))).lower()
            == "completed"
            for task in async_history
        )

        failed = sum(
            str(task.get("Status", task.get("status", ""))).lower()
            == "failed"
            for task in async_history
        )

        pending = total - completed - failed

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Tasks", total)
        col2.metric("Completed", completed)
        col3.metric("Pending", pending)
        col4.metric("Failed", failed)

        st.markdown("---")
        st.subheader("📈 Task Execution Time")

        df = pd.DataFrame(async_history)

        execution_time_column = next(
            (
                column for column in ("Execution Time", "execution_time")
                if column in df.columns
            ),
            None
        )

        if execution_time_column:
            df[execution_time_column] = pd.to_numeric(
                df[execution_time_column],
                errors="coerce"
            )

            task_name_column = next(
                (
                    column for column in ("Task Name", "task_name", "Name")
                    if column in df.columns
                ),
                None
            )

            if task_name_column:
                df["Task Label"] = [
                    f"{name} #{index + 1}"
                    for index, name in enumerate(df[task_name_column])
                ]
                chart_data = df.set_index("Task Label")[execution_time_column]
            else:
                chart_data = df[execution_time_column]

            st.bar_chart(chart_data)
        else:
            st.info(
                "No execution-time field is available in the saved task records."
            )

        st.markdown("---")
        st.subheader("📋 Complete Task History")
        st.dataframe(df, use_container_width=True)

        if st.button(
            "🗑 Clear Task History",
            use_container_width=True
        ):
            clear_async_history()
            st.success("Task history cleared!")
            st.rerun()

    else:
        st.info(
            "No async task history available. "
            "Click Run New Async Tasks to begin."
        )


# EXECUTION PROFILER PAGE - DEVELOPMENT 6
# ==========================================

elif page == "Execution Profiler":

    st.header("⚡ Advanced Python Execution Profiler")

    st.write(
        "Measure Python program execution time, "
        "CPU usage and memory consumption."
    )

    st.markdown("---")

    project_dir = Path(__file__).resolve().parent

    history_file = project_dir / "execution_history.json"

    # ======================================
    # PYTHON FILE SELECTION
    # ======================================

    st.subheader("🐍 Select Python Program")

    python_files = sorted(
        str(file.relative_to(project_dir))
        for file in project_dir.rglob("*.py")
        if not any(
            part in {"venv", ".venv", "__pycache__", ".git"}
            for part in file.parts
        )
        and file.name not in {
            "dashboard.py",
            "execution_profiler.py"
        }
    )

    if python_files:

        selected_file = st.selectbox(
            "Choose Python file",
            python_files,
            index=(
                python_files.index("sample.py")
                if "sample.py" in python_files
                else 0
            )
        )

        st.caption(f"Selected file: {selected_file}")

        st.warning(
            "Only execute Python programs you trust."
        )

        # ==================================
        # RUN PROFILER
        # ==================================

        if st.button(
            "▶ Run Execution Profiler",
            use_container_width=True
        ):

            try:

                program_path = (
                    project_dir / selected_file
                ).resolve()

                program_path.relative_to(project_dir)

                if program_path.suffix.lower() != ".py":
                    raise ValueError(
                        "Only Python files are supported."
                    )

                if not program_path.is_file():
                    raise FileNotFoundError(
                        "Python file not found."
                    )

                with st.spinner(
                    "Profiling Python program..."
                ):

                    result = profile_program(
                        str(program_path)
                    )

                if not isinstance(result, dict):
                    raise RuntimeError(
                        "Profiler did not return a result dictionary. "
                        "Check execution_profiler.py."
                    )

                st.session_state.last_execution = result

                st.success(
                    f"Profiling finished: {result['Status']}"
                )

            except Exception as error:

                st.error(f"Profiler Error: {error}")

    else:

        st.warning(
            "No Python programs found in your project folder."
        )

    # ======================================
    # LATEST EXECUTION RESULTS
    # ======================================

    result = st.session_state.last_execution

    if result:

        st.markdown("---")

        st.subheader("📊 Latest Execution Results")

        if result["Status"] == "Completed":
            st.success("Execution Completed")
        else:
            st.error("Execution Failed")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "⏱ Execution Time",
            f'{result["Execution Time"]:.3f} sec'
        )

        col2.metric(
            "🖥 Average CPU",
            f'{result["Average CPU Usage"]:.2f}%'
        )

        col3.metric(
            "💾 Peak Memory",
            f'{result["Peak Memory (MB)"]:.2f} MB'
        )

        col4, col5 = st.columns(2)

        col4.metric(
            "Process ID",
            result["PID"]
        )

        col5.metric(
            "CPU Time",
            f'{result["CPU Time"]:.3f} sec'
        )

        st.markdown("---")

        st.subheader("📄 Program Output")

        st.code(
            result["Output"] or "No output produced."
        )

        if result["Errors"]:

            st.subheader("⚠️ Error Details")

            st.code(result["Errors"])

    # ======================================
    # PERSISTENT EXECUTION HISTORY
    # ======================================

    st.markdown("---")

    st.subheader("📚 Execution History")

    try:

        if history_file.exists():

            import json

            with open(history_file, "r", encoding="utf-8") as file:
                saved_history = json.load(file)

            if saved_history:

                history_df = pd.DataFrame(saved_history)

                st.metric(
                    "Total Executions",
                    len(history_df)
                )

                st.dataframe(
                    history_df,
                    use_container_width=True
                )

                # EXECUTION TIME GRAPH

                st.subheader("⏱ Execution Time History")

                if "Execution Time" in history_df.columns:

                    st.line_chart(
                        history_df,
                        y="Execution Time"
                    )

                # CPU GRAPH

                st.subheader("🖥 CPU Usage History")

                if "Average CPU Usage" in history_df.columns:

                    st.line_chart(
                        history_df,
                        y="Average CPU Usage"
                    )

                # MEMORY GRAPH

                st.subheader("💾 Memory Usage History")

                if "Peak Memory (MB)" in history_df.columns:

                    st.line_chart(
                        history_df,
                        y="Peak Memory (MB)"
                    )

                # CSV EXPORT

                st.markdown("---")

                st.subheader("📥 Export Execution Report")

                st.download_button(
                    "Download Execution History CSV",
                    data=history_df.to_csv(index=False),
                    file_name="tachyonpulse_execution_history.csv",
                    mime="text/csv",
                    use_container_width=True
                )

            else:

                st.info("No execution history available.")

        else:

            st.info(
                "Run a Python program to generate execution history."
            )

    except Exception as error:

        st.error(f"History loading error: {error}")

    # ======================================
    # CLEAR EXECUTION HISTORY
    # ======================================

    if st.button("🗑 Clear Execution History"):

        if history_file.exists():
            history_file.unlink()

        report_file = project_dir / "execution_report.csv"

        if report_file.exists():
            report_file.unlink()

        st.session_state.execution_history = []
        st.session_state.last_execution = None

        st.success("Execution history cleared!")

        st.rerun()
# ==========================================
# FUNCTION PROFILER PAGE
# ==========================================

elif page == "Function Profiler":

    render_function_profiler(Path(__file__).resolve().parent)

# ==========================================
# EXTERNAL PROCESS PROFILER PAGE
# ==========================================

elif page == "External Process Profiler":

    render_external_profiler(
        Path(__file__).resolve().parent
    )
# ==========================================
# ABOUT PROJECT PAGE
# ==========================================
elif page == "Async Blocking Detector":

    st.title("🔍 Async Blocking Call Detector")

    st.markdown(
        "Detect potential blocking operations inside Python async functions."
    )

    st.info(
        "This tool performs static source-code analysis. "
        "It does not execute the selected Python file."
    )

    file_path = st.text_input(
        "Enter Python file path",
        value="async_blocking_sample.py"
    )

    if st.button("Analyze Python File"):

        try:
            findings = analyze_file(file_path)

            st.subheader("Analysis Results")

            if findings:
                st.error(
                    f"Found {len(findings)} potential blocking call(s)."
                )

                df = pd.DataFrame(findings)
                st.dataframe(df, use_container_width=True)

            else:
                st.success("No known blocking calls found!")

            st.success("Analysis completed.")

        except FileNotFoundError:
            st.error("Python file not found. Check the file path.")

        except SyntaxError as error:
            st.error(f"Python syntax error: {error}")

        except Exception as error:
            st.error(f"Analysis failed: {error}")

elif page == "Runtime Blocking Detector":

    st.title("⏱️ Runtime Blocking-Time Detector")

    st.markdown(
        "Measure blocking operations and maintain detection history."
    )

    st.info(
        "This test runs a sample workload inside the detector. "
        "It does not attach to an external process."
    )

    st.metric("Detection Threshold", "50 ms")

    if st.button("Start Runtime Detection"):
        try:
            with st.spinner("Measuring blocking operations..."):
                result = subprocess.run(
                    [sys.executable, "runtime_block_detector.py"],
                    capture_output=True,
                    text=True,
                    timeout=15
                )

            if result.returncode == 0:
                st.subheader("Latest Runtime Analysis")
                st.code(result.stdout, language="text")

                function_match = re.search(r"Function\s*:\s*(.+)", result.stdout)
                line_match = re.search(r"Line\s*:\s*(\d+)", result.stdout)
                duration_match = re.search(
                    r"Duration\s*:\s*([\d.]+)\s*ms", result.stdout
                )
                threshold_match = re.search(
                    r"Threshold\s*:\s*([\d.]+)\s*ms", result.stdout
                )

                if "BLOCKING DETECTED" in result.stdout:
                    save_detection({
                        "function": function_match.group(1).strip()
                            if function_match else "Unknown",
                        "line": int(line_match.group(1))
                            if line_match else 0,
                        "duration_ms": float(duration_match.group(1))
                            if duration_match else 0.0,
                        "threshold_ms": float(threshold_match.group(1))
                            if threshold_match else 50.0,
                        "status": "Blocking detected"
                    })
                    st.error("Blocking operation detected!")
                else:
                    save_detection({
                        "function": "None",
                        "line": 0,
                        "duration_ms": 0.0,
                        "threshold_ms": 50.0,
                        "status": "No blocking detected"
                    })
                    st.success(
                        "No blocking operation exceeded the threshold."
                    )
            else:
                st.error("Runtime detector execution failed.")
                st.code(result.stderr)

        except subprocess.TimeoutExpired:
            st.error("Runtime detection timed out.")
        except Exception as error:
            st.error(f"Error: {error}")

    st.markdown("---")
    st.subheader("📊 Runtime Detection History")

    runtime_history = load_runtime_history()

    if runtime_history:
        df = pd.DataFrame(runtime_history)

        if "status" not in df.columns:
            df["status"] = (
                df["Status"] if "Status" in df.columns else "Unknown"
            )

        defaults_for_history = {
            "duration_ms": 0.0,
            "timestamp": "Unknown",
            "function": "Unknown",
            "line": 0,
            "threshold_ms": 50.0
        }
        for column, default_value in defaults_for_history.items():
            if column not in df.columns:
                df[column] = default_value

        df["status"] = df["status"].fillna("Unknown").astype(str)
        detected = df[
            df["status"].str.strip().str.lower() == "blocking detected"
        ]

        col1, col2, col3 = st.columns(3)
        col1.metric("Total Tests", len(df))
        col2.metric("Blocking Events", len(detected))

        average_duration = (
            pd.to_numeric(detected["duration_ms"], errors="coerce").mean()
            if not detected.empty else 0
        )
        if pd.isna(average_duration):
            average_duration = 0

        col3.metric(
            "Average Blocking Duration",
            f"{average_duration:.2f} ms"
        )

        if not detected.empty:
            st.markdown("### Blocking Duration Chart")
            chart_data = detected[["timestamp", "duration_ms"]].copy()
            chart_data["timestamp"] = pd.to_datetime(
                chart_data["timestamp"], errors="coerce"
            )
            chart_data["duration_ms"] = pd.to_numeric(
                chart_data["duration_ms"], errors="coerce"
            )
            chart_data = chart_data.dropna(
                subset=["timestamp", "duration_ms"]
            )

            if not chart_data.empty:
                chart_data = chart_data.set_index("timestamp")
                st.line_chart(
                    chart_data,
                    y="duration_ms",
                    use_container_width=True
                )

        st.markdown("### Previous Detection Records")
        st.dataframe(
            df.iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

        if st.button("Clear Detection History"):
            clear_runtime_history()
            st.success("Detection history cleared.")
            st.rerun()
    else:
        st.info(
            "No runtime history available. Run a detection to create records."
        )


# ==========================================
# FUNCTION-LEVEL BLOCKING DETECTOR PAGE
# ==========================================

elif page == "Event-Loop Blocker Detector":

    st.header("Event-Loop Blocker Detector")
    st.caption("Detect blocking operations exceeding 50 milliseconds.")

    report_file = Path("event_loop_blocker_report.json")

    if st.button("Run Event-Loop Detection"):

        with st.spinner("Analyzing event loop..."):

            result = subprocess.run(
                [sys.executable, "event_loop_blocker.py"],
                capture_output=True,
                text=True
            )

        st.code(result.stdout)

        if result.returncode != 0:
            st.error("Detector execution failed.")
            st.code(result.stderr)

    st.markdown("---")
    st.subheader("Latest Detection Report")

    if report_file.exists():

        with open(report_file, "r", encoding="utf-8") as file:
            report = json.load(file)

        if report:

            df = pd.DataFrame(report)

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Total Blocking Events", len(df))

            with col2:
                st.metric("Detection Threshold", "50 ms")

            st.dataframe(df, use_container_width=True)

            st.download_button(
                "Download Detection Report",
                data=json.dumps(report, indent=4),
                file_name="event_loop_blocker_report.json",
                mime="application/json"
            )

        else:
            st.info("No blocking events detected.")

    else:
        st.info("No report available. Run detection first.")
elif page == "Function-Level Blocking Detector":

    st.title("Function-Level Blocking Detector")

    st.markdown(
        "Analyze actual blocking functions and view detection reports."
    )

    report_file = (
        Path(__file__).resolve().parent
        / "async_blocking_report.json"
    )

    if st.button("Refresh Blocking Analysis", use_container_width=True):

        if report_file.exists():

            try:
                report = json.loads(
                    report_file.read_text(encoding="utf-8")
                )

                events = report.get("events", [])

                st.subheader("Latest Blocking Analysis")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Total Blocking Events",
                    report.get("total_events", len(events))
                )

                col2.metric(
                    "Threshold",
                    f"{report.get('threshold_ms', 0)} ms"
                )

                average = (
                    sum(e.get("duration_ms", 0) for e in events)
                    / len(events)
                    if events else 0
                )

                col3.metric(
                    "Average Duration",
                    f"{average:.2f} ms"
                )

                if events:

                    st.error("Blocking functions detected!")

                    df = pd.DataFrame(events)

                    st.subheader("Function Details")

                    st.dataframe(
                        df,
                        use_container_width=True,
                        hide_index=True
                    )

                    st.subheader("Blocking Duration Chart")

                    chart_df = df[
                        ["function", "duration_ms"]
                    ].set_index("function")

                    st.bar_chart(chart_df)

                    st.download_button(
                        "Download JSON Report",
                        data=report_file.read_bytes(),
                        file_name="async_blocking_report.json",
                        mime="application/json"
                    )

                else:
                    st.success("No blocking functions detected.")

            except Exception as error:
                st.error(f"Report reading failed: {error}")

        else:
            st.warning(
                "No report found. Run async_blocking_detector.py first."
            )

    else:
        st.info(
            "Click Refresh Blocking Analysis to load the latest report."
        )
elif page == "Overhead Audit":

    st.title("⚡ TachyonPulse Overhead Audit")

    st.write("Measure profiler performance overhead against the 2% target.")

    report_file = Path("overhead_audit_report.json")

    if st.button("Run Overhead Audit"):

        result = subprocess.run(
            [sys.executable, "overhead_audit.py"],
            capture_output=True,
            text=True
        )

        st.text(result.stdout)

        if result.stderr:
            st.error(result.stderr)

    if report_file.exists():

        with open(report_file, "r", encoding="utf-8") as file:
            audit = json.load(file)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Baseline Time",
            f"{audit.get('baseline_seconds', 0):.6f} s"
        )

        col2.metric(
            "Profiled Time",
            f"{audit.get('profiled_seconds', 0):.6f} s"
        )

        col3.metric(
            "Overhead",
            f"{audit.get('overhead_percent', 0):.2f}%"
        )

        if audit.get("overhead_percent", 100) < 2:
            st.success("Overhead is within the 2% target!")
        else:
            st.warning("Overhead is above the 2% target.")

    else:
        st.info("No audit report found. Click Run Overhead Audit.")
elif page == "About Project":

    st.title("⚡ About TachyonPulse")

    st.write("""
    TachyonPulse is a Python-based performance
    monitoring and profiling project.

    Main Features:

    - CPU monitoring
    - Memory monitoring
    - Process monitoring
    - Thread monitoring
    - CPU performance graphs
    - Memory performance graphs
    - Thread history graphs
    - Maximum performance tracking
    - Monitoring duration
    - Performance readings counter
    - CSV performance report export
    - Async task monitoring
    - Async execution history
    - Async performance graphs
    - Python execution-time profiling
    - Child-process CPU monitoring
    - Average CPU usage calculation
    - Peak memory monitoring
    - Program execution status
    - Error tracking
    - Execution output reporting
    - Persistent execution history
    - Execution time charts
    - CPU usage charts
    - Memory usage charts
    - Execution report CSV export
    - Function profiling
    - External process profiling
    - Flamegraph generation
    - Async blocking-call detection
    - Runtime blocking-time detection
    - Runtime detection history

    Technology Stack:

    - Python
    - Streamlit
    - FastAPI
    - psutil
    - Pandas
    - asyncio
    - Git and GitHub
    """)


# FOOTER
# ==========================================

st.markdown("---")

st.caption(
    "TachyonPulse | Performance Monitoring System"
)

st.caption(
    "Developed using Python and Streamlit"
)

st.caption(
    "Last updated: "
    + datetime.now().strftime("%d-%m-%Y %H:%M:%S")
)


# ==========================================
# MANUAL REFRESH
# ==========================================

if st.button("🔄 Refresh Metrics"):

    st.cache_data.clear()

    st.rerun()


# ==========================================
# AUTO REFRESH
# ==========================================

if auto_refresh:

    time.sleep(refresh_interval)

    st.cache_data.clear()

    st.rerun()