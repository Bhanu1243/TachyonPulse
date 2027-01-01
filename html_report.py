import html
import json
from datetime import datetime
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "reports"

REPORT_FILES = [
    "baseline_profile.json",
    "current_profile.json",
    "performance_comparison.json",
    "regression_analysis.json",
    "overhead_audit_report.json",
]


def render_value(value, depth=0):
    """Safely render nested report data as HTML."""

    if depth > 8:
        return (
            '<pre class="data">'
            + html.escape(json.dumps(value, indent=2, default=str))
            + '</pre>'
        )

    if isinstance(value, dict):
        if not value:
            return '<span class="muted">No data</span>'

        rows = []

        for key, item in value.items():
            rows.append(
                "<tr>"
                f"<th>{html.escape(str(key))}</th>"
                f"<td>{render_value(item, depth + 1)}</td>"
                "</tr>"
            )

        return '<table class="data-table">' + "".join(rows) + "</table>"

    if isinstance(value, list):
        if not value:
            return '<span class="muted">No records</span>'

        if all(isinstance(item, dict) for item in value):
            columns = list(dict.fromkeys(
                key for item in value for key in item.keys()
            ))

            header = "".join(
                f"<th>{html.escape(str(column))}</th>"
                for column in columns
            )

            rows = []

            for item in value:
                cells = "".join(
                    "<td>"
                    + render_value(item.get(column), depth + 1)
                    + "</td>"
                    for column in columns
                )
                rows.append(f"<tr>{cells}</tr>")

            return (
                '<div class="table-scroll"><table class="data-table">'
                f"<thead><tr>{header}</tr></thead>"
                f"<tbody>{''.join(rows)}</tbody>"
                "</table></div>"
            )

        items = "".join(
            f"<li>{render_value(item, depth + 1)}</li>"
            for item in value
        )

        return f"<ul>{items}</ul>"

    if value is None:
        return '<span class="muted">Not available</span>'

    if isinstance(value, bool):
        status_class = "good" if value else "bad"
        return (
            f'<span class="{status_class}">'
            f"{str(value).upper()}</span>"
        )

    if isinstance(value, (int, float)):
        return f'<span class="number">{html.escape(str(value))}</span>'

    return html.escape(str(value))


def build_html_report():
    """Build and save the TachyonPulse HTML performance report."""

    reports = {}
    errors = []
    missing = []

    for filename in REPORT_FILES:
        path = BASE_DIR / filename

        if not path.exists():
            missing.append(filename)
            continue

        try:
            reports[filename] = json.loads(
                path.read_text(encoding="utf-8")
            )
        except (json.JSONDecodeError, OSError) as error:
            errors.append(f"{filename}: {error}")

    if not reports:
        raise RuntimeError("No valid performance reports were found.")

    baseline = reports.get("baseline_profile.json", {})
    current = reports.get("current_profile.json", {})
    comparison = reports.get("performance_comparison.json", {})
    overhead = reports.get("overhead_audit_report.json", {})

    program = (
        current.get("program")
        or baseline.get("program")
        or comparison.get("program")
        or "TachyonPulse"
    )

    generated_at = datetime.now().astimezone().strftime(
        "%d %B %Y, %I:%M:%S %p %Z"
    )

    cards = [
        ("Program", program),
        ("Reports Included", len(reports)),
        ("Functions Compared", comparison.get("function_count", "N/A")),
        ("Profiler Overhead",
         f"{overhead['overhead_percent']:.2f}%"
         if isinstance(overhead.get("overhead_percent"), (int, float))
         else "N/A"),
        ("Audit Status", overhead.get("status", "N/A")),
    ]

    card_html = "".join(
        '<div class="card">'
        f'<div class="card-label">{html.escape(str(label))}</div>'
        f'<div class="card-value">{html.escape(str(value))}</div>'
        '</div>'
        for label, value in cards
    )

    sections = []

    for filename, data in reports.items():
        sections.append(
            '<section class="report-section">'
            f"<h2>{html.escape(filename)}</h2>"
            f"{render_value(data)}"
            "</section>"
        )

    missing_html = ""

    if missing:
        missing_html = (
            "<h3>Reports not available</h3><ul>"
            + "".join(
                f"<li>{html.escape(name)}</li>" for name in missing
            )
            + "</ul>"
        )

    errors_html = ""

    if errors:
        errors_html = (
            '<div class="notice">'
            "<h3>Report loading warnings</h3><ul>"
            + "".join(
                f"<li>{html.escape(error)}</li>" for error in errors
            )
            + "</ul></div>"
        )

    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TachyonPulse Performance Report</title>
<style>
* {{ box-sizing: border-box; }}

body {{
    margin: 0;
    padding: 30px;
    background: #0e1117;
    color: #e6edf3;
    font-family: Arial, sans-serif;
}}

.container {{
    max-width: 1200px;
    margin: auto;
}}

header {{
    padding: 28px;
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    margin-bottom: 24px;
}}

h1 {{ color: #58a6ff; margin-top: 0; }}
h2 {{ color: #79c0ff; }}
h3 {{ color: #d2e3fc; }}

.muted {{ color: #8b949e; }}
.number {{ color: #a5d6ff; }}

.cards {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 14px;
    margin-bottom: 24px;
}}

.card {{
    padding: 18px;
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 10px;
    overflow-wrap: anywhere;
}}

.card-label {{
    color: #8b949e;
    font-size: 13px;
    margin-bottom: 10px;
}}

.card-value {{
    color: #58a6ff;
    font-size: 20px;
    font-weight: bold;
}}

.report-section {{
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 20px;
    overflow-wrap: anywhere;
}}

.data-table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0;
}}

.data-table th, .data-table td {{
    text-align: left;
    vertical-align: top;
    border: 1px solid #30363d;
    padding: 10px;
}}

.data-table th {{
    background: #21262d;
    color: #79c0ff;
}}

.data-table td {{
    overflow-wrap: anywhere;
}}

.table-scroll {{ overflow-x: auto; }}

pre {{
    white-space: pre-wrap;
    overflow-wrap: anywhere;
}}

.data {{
    background: #0d1117;
    border-radius: 6px;
    padding: 12px;
}}

.good {{ color: #3fb950; font-weight: bold; }}
.bad {{ color: #f85149; font-weight: bold; }}

.notice {{
    padding: 15px;
    background: #302316;
    border: 1px solid #9e6a03;
    border-radius: 8px;
    margin-bottom: 20px;
}}

footer {{
    margin-top: 30px;
    color: #8b949e;
    text-align: center;
    font-size: 13px;
}}

@media print {{
    body {{ background: white; color: #222; padding: 10px; }}
    header, .card, .report-section {{
        background: white;
        color: #222;
        border: 1px solid #ccc;
        break-inside: avoid;
    }}
    h1, h2, h3, .card-value, .data-table th {{
        color: #222;
    }}
    .data-table th, .data-table td {{ border-color: #ccc; }}
}}
</style>
</head>
<body>
<div class="container">

<header>
<h1>⚡ TachyonPulse</h1>
<h2>Performance Analysis Report</h2>
<p>Zero-Overhead Production Async &amp; Thread Profiler</p>
<p>Program: {html.escape(str(program))}</p>
<p>Generated: {html.escape(generated_at)}</p>
</header>

<div class="cards">
{card_html}
</div>

{errors_html}
{missing_html}

{''.join(sections)}

<footer>
TachyonPulse | Performance Monitoring System<br>
Generated from local profiling reports.
</footer>

</div>
</body>
</html>
"""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = OUTPUT_DIR / (
        f"tachyonpulse_performance_report_{timestamp}.html"
    )

    output_path.write_text(document, encoding="utf-8")

    return document, output_path
