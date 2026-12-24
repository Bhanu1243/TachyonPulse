
import streamlit as st
import subprocess
import sys
import psutil
from pathlib import Path
import streamlit.components.v1 as components


def render_external_profiler(project_dir):

    st.header("🔬 External Process Profiler")

    st.write(
        "Attach to an existing Python process, collect stack samples "
        "and generate an interactive flamegraph."
    )

    st.markdown("---")

    pid = st.number_input(
        "Enter Running Python Process PID",
        min_value=1,
        value=9208,
        step=1
    )

    duration = st.selectbox(
        "Sampling Duration (seconds)",
        [5, 10, 15, 20, 30, 60],
        index=2
    )

    st.warning(
        "Keep the target Python application running during profiling."
    )

    if st.button("▶ Start External Profiling", use_container_width=True):

        try:
            process = psutil.Process(int(pid))

            if not process.is_running():
                st.error("The selected process is not running.")
                return

            if "python" not in process.name().lower():
                st.error("Please enter a Python process PID.")
                return

            stacks_file = project_dir / "stacks.txt"
            flamegraph_file = project_dir / "pid_flamegraph.html"

            base_command = [
                sys.executable,
                "-m",
                "profiling.sampling",
                "attach",
                "--duration",
                str(duration)
            ]

            # Collect collapsed stack data
            with st.spinner("Collecting stack samples..."):

                stack_command = base_command + [
                    "--collapsed",
                    "-o",
                    str(stacks_file),
                    str(int(pid))
                ]

                stack_result = subprocess.run(
                    stack_command,
                    cwd=str(project_dir),
                    capture_output=True,
                    text=True,
                    timeout=duration + 60
                )

            st.subheader("📊 Stack Sampling Results")

            st.code(
                stack_result.stdout
                or stack_result.stderr
                or "No output received."
            )

            if stack_result.returncode != 0:
                st.error("Stack sampling failed.")
                return

            st.success("Stack sampling completed!")

            # Generate flamegraph
            with st.spinner("Generating flamegraph..."):

                flame_command = base_command + [
                    "--flamegraph",
                    "-o",
                    str(flamegraph_file),
                    str(int(pid))
                ]

                flame_result = subprocess.run(
                    flame_command,
                    cwd=str(project_dir),
                    capture_output=True,
                    text=True,
                    timeout=duration + 60
                )

            st.subheader("🔥 Flamegraph Generation")

            st.code(
                flame_result.stdout
                or flame_result.stderr
                or "No output received."
            )

            if flame_result.returncode != 0:
                st.error("Flamegraph generation failed.")
                return

            st.success("Flamegraph generated successfully!")

            # Show generated files
            st.markdown("---")
            st.subheader("📁 Generated Reports")

            if stacks_file.exists():

                st.download_button(
                    "Download Collapsed Stack Data",
                    data=stacks_file.read_bytes(),
                    file_name="stacks.txt",
                    mime="text/plain"
                )

            if flamegraph_file.exists():

                html_data = flamegraph_file.read_text(
                    encoding="utf-8"
                )

                st.download_button(
                    "Download Flamegraph HTML",
                    data=html_data,
                    file_name="pid_flamegraph.html",
                    mime="text/html"
                )

                st.markdown("---")
                st.subheader("🔥 Interactive Flamegraph")

                components.html(
                    html_data,
                    height=750,
                    scrolling=True
                )

        except psutil.NoSuchProcess:
            st.error("Process not found. Check the PID.")

        except psutil.AccessDenied:
            st.error("Access denied while inspecting the process.")

        except subprocess.TimeoutExpired:
            st.error("Profiling timed out.")

        except Exception as error:
            st.error(f"External profiler error: {error}")

    st.markdown("---")
    st.caption("TachyonPulse | External Sampling Profiler")
