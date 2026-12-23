"""Function Profiler page for the TachyonPulse dashboard."""

from pathlib import Path

import pandas as pd
import streamlit as st

from function_profiler import profile_functions


# Column names we accept from function_profiler.py (lower case, no spaces/_)
ALIASES = {
    "Function": ["function", "functionname", "name", "func"],
    "Calls": ["calls", "callcount", "numberofcalls", "ncalls"],
    "Self Time (s)": ["selftime", "totaltime", "tottime", "ownsec", "selftime(s)",
                      "totaltime(s)", "totaltime(sec)"],
    "Cumulative Time (s)": ["cumulativetime", "cumtime", "cumulativetime(s)",
                            "cumulativetime(sec)"],
    "Execution Time (s)": ["executiontime", "time", "executiontime(s)",
                           "executiontime(sec)"],
}


def to_dataframe(report):
    """Turn the profiler result into a table with standard column names."""
    if isinstance(report, dict):
        if report.get("Errors") or report.get("error"):
            raise RuntimeError(report.get("Errors") or report.get("error"))
        for key in ("Functions", "functions", "results", "report"):
            if key in report:
                report = report[key]
                break

    df = pd.DataFrame(report)
    rename = {}
    for column in df.columns:
        key = str(column).lower().replace(" ", "").replace("_", "")
        for standard, names in ALIASES.items():
            if key in names and standard not in rename.values():
                rename[column] = standard
    return df.rename(columns=rename)


def render_function_profiler(project_dir):
    st.header("🔬 Function Profiler")
    st.write("See how often each function runs and how long it takes.")

    skip_dirs = {"venv", ".venv", "__pycache__", ".git"}
    skip_files = {"dashboard.py", "function_page.py",
                  "function_profiler.py", "execution_profiler.py"}
    files = sorted(
        str(path.relative_to(project_dir))
        for path in project_dir.rglob("*.py")
        if not skip_dirs.intersection(path.relative_to(project_dir).parts)
        and path.name not in skip_files
    )

    if not files:
        st.warning("No Python programs found in your project folder.")
        return

    selected = st.selectbox(
        "Choose Python file", files,
        index=files.index("sample.py") if "sample.py" in files else 0,
        key="function_file",
    )
    st.warning("Only profile Python programs you trust.")

    if st.button("▶ Run Function Profiler"):
        # Drop the old result so a failed run cannot show stale data
        st.session_state.pop("function_report", None)
        try:
            with st.spinner("Profiling functions..."):
                report = profile_functions(str(project_dir / selected))
            st.session_state.function_report = (selected, to_dataframe(report))
        except Exception as error:
            st.error(f"Function profiler error: {error}")

    if "function_report" not in st.session_state:
        return

    profiled_file, df = st.session_state.function_report
    st.subheader(f"Results for {profiled_file}")

    if df.empty:
        st.info("The profiler returned no functions.")
        return

    time_columns = [c for c in ("Self Time (s)", "Execution Time (s)",
                                "Cumulative Time (s)") if c in df.columns]

    if "Function" not in df.columns or not time_columns:
        st.error("Unrecognised column names: "
                 + ", ".join(map(str, df.columns)))
        st.dataframe(df)
        return

    df = df.copy()
    for column in time_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Self time comes first: cumulative time would just favour main()
    main_time = time_columns[0]
    df = df.sort_values(main_time, ascending=False).reset_index(drop=True)

    col1, col2 = st.columns(2)
    col1.metric("Functions", len(df))
    if "Calls" in df.columns:
        # cProfile writes recursive calls as "total/primitive"
        calls = pd.to_numeric(
            df["Calls"].astype(str).str.split("/").str[0], errors="coerce"
        )
        col2.metric("Total Calls", int(calls.sum()))

    if df[main_time].notna().any():
        slowest = df.iloc[0]
        st.error(f"🐢 Slowest function: {slowest['Function']} "
                 f"({slowest[main_time]:.6f} s, {main_time[:-4].lower()})")

    st.dataframe(df, hide_index=True)

    st.subheader(f"Top 10 by {main_time}")
    top = df.head(10).copy()
    # Two functions can share a name, so add file and line to keep bars apart
    if {"File", "Line"}.issubset(top.columns):
        top["Function"] = (top["Function"] + " (" + top["File"] + ":"
                           + top["Line"].astype(str) + ")")
    st.bar_chart(top, x="Function", y=main_time)

    st.download_button(
        "📥 Download Function Report (CSV)",
        data=df.to_csv(index=False),
        file_name=f"tachyonpulse_functions_{Path(profiled_file).stem}.csv",
        mime="text/csv",
    )