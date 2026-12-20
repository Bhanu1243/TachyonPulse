
import streamlit as st
import pandas as pd
import time
import re
import asyncio
from datetime import datetime

from monitor import get_system_metrics
from process_monitor import get_process_metrics
from thread_monitor import get_thread_metrics

from async_monitor import (
    run_async_monitor,
    save_history,
    load_history,
    clear_history
)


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
# SESSION STATE INITIALIZATION
# ==========================================

if "performance_history" not in st.session_state:
    st.session_state.performance_history = []

if "max_cpu" not in st.session_state:
    st.session_state.max_cpu = 0.0

if "max_memory" not in st.session_state:
    st.session_state.max_memory = 0.0

if "max_threads" not in st.session_state:
    st.session_state.max_threads = 0

if "monitor_start_time" not in st.session_state:
    st.session_state.monitor_start_time = time.time()


# ==========================================
# HEADER
# ==========================================

st.title("⚡ TachyonPulse")

st.subheader(
    "Zero-Overhead Production Async & Thread Profiler"
)

st.caption("Real-Time Performance Monitoring Dashboard")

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

st.sidebar.caption("TachyonPulse v2.2")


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


# Keep latest 60 readings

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

    # Monitoring information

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

    # Main metrics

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

    # Performance graphs

    st.header("📈 Live Performance Graphs")

    history = st.session_state.performance_history

    if len(history) > 0:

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

        # CSV export

        st.markdown("---")

        st.subheader("📥 Export Performance Report")

        csv_data = history_df.to_csv(
            index=False
        )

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

    # Advanced performance analysis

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

    # System information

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

                results = asyncio.run(
                    run_async_monitor()
                )

                save_history(results)

            st.success(
                "Async tasks completed and saved successfully!"
            )

        except Exception as error:

            st.error(f"Async monitoring error: {error}")

    history = load_history()

    st.markdown("---")

    st.subheader("📊 Async Performance Statistics")

    if history:

        total = len(history)

        completed = sum(
            task.get("Status") == "Completed"
            for task in history
        )

        failed = sum(
            task.get("Status") == "Failed"
            for task in history
        )

        pending = total - completed - failed

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Tasks", total)

        col2.metric("Completed", completed)

        col3.metric("Pending", pending)

        col4.metric("Failed", failed)

        st.markdown("---")

        st.subheader("📈 Task Execution Time")

        df = pd.DataFrame(history)

        if "Execution Time" in df.columns:

            df["Execution Time"] = pd.to_numeric(
                df["Execution Time"],
                errors="coerce"
            )

            df["Task Label"] = [
                f"{task.get('Task Name', 'Task')} #{i + 1}"
                for i, task in enumerate(history)
            ]

            st.bar_chart(
                df.set_index("Task Label")["Execution Time"]
            )

        st.markdown("---")

        st.subheader("📋 Complete Task History")

        st.dataframe(
            df,
            use_container_width=True
        )

        if st.button(
            "🗑 Clear Task History",
            use_container_width=True
        ):

            clear_history()

            st.success("Task history cleared!")

            st.rerun()

    else:

        st.info(
            "No async task history available. "
            "Click Run New Async Tasks to begin."
        )


# ==========================================
# ABOUT PROJECT PAGE
# ==========================================

elif page == "About Project":

    st.header("About TachyonPulse")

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

    Technology Stack:

    - Python
    - Streamlit
    - FastAPI
    - psutil
    - Pandas
    - asyncio
    - Git and GitHub
    """)


# ==========================================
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
