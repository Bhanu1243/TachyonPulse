import streamlit as st
from monitor import get_system_metrics
from process_monitor import get_process_metrics
from thread_monitor import get_thread_metrics

st.set_page_config(
    page_title="TachyonPulse Dashboard",
    page_icon="?",
    layout="wide"
)

st.title("? TachyonPulse Dashboard")
st.subheader("System Performance Monitoring")

if st.button("Refresh Metrics"):
    st.rerun()

system = get_system_metrics()
process = get_process_metrics()
threads = get_thread_metrics()

st.success("Monitoring System Active")

col1, col2, col3 = st.columns(3)

col1.metric("CPU Usage", process["CPU Usage"])
col2.metric("Memory Usage", process["Memory Usage"])
col3.metric("Thread Count", process["Thread Count"])

st.header("System Metrics")
st.json(system)

st.header("Process Details")
st.json(process)

st.header("Thread Details")
st.json(threads)
