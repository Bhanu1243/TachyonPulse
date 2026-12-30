import React, { useEffect, useState } from "react";

function DifferentialFlamegraph() {
  const [report, setReport] = useState(null);
  const [status, setStatus] = useState("Loading differential report...");
  const [error, setError] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/differential-flamegraph")
      .then(response => {
        if (!response.ok) {
          throw new Error("Unable to fetch differential report");
        }
        return response.json();
      })
      .then(data => {
        if (!data || !data.functions) {
          throw new Error("Invalid differential report");
        }
        setReport(data);
        setStatus("Differential report loaded successfully");
      })
      .catch(err => {
        setError(err.message);
        setStatus("Failed to load report");
      });
  }, []);

  if (error) {
    return (
      <section className="flamegraph-container">
        <h2>Differential Flamegraph</h2>
        <p>{status}</p>
        <p style={{ color: "#ff6b6b" }}>{error}</p>
      </section>
    );
  }

  if (!report) {
    return (
      <section className="flamegraph-container">
        <h2>Differential Flamegraph</h2>
        <p>{status}</p>
      </section>
    );
  }

  const functions = report.functions;
  const maxDifference = Math.max(
    ...functions.map(item => Math.abs(item.difference || 0)),
    0.000001
  );

  const statusColors = {
    faster: "#22c55e",
    slower: "#ef4444",
    unchanged: "#9ca3af",
    new: "#3b82f6",
    removed: "#a855f7"
  };

  return (
    <section className="flamegraph-container differential-container">
      <h2>⚡ Differential Flamegraph</h2>
      <p>{status}</p>

      <div className="differential-summary">
        <div>Total Functions: {report.summary.total_functions}</div>
        <div style={{ color: "#22c55e" }}>
          Faster: {report.summary.faster}
        </div>
        <div style={{ color: "#ef4444" }}>
          Slower: {report.summary.slower}
        </div>
        <div>Unchanged: {report.summary.unchanged}</div>
        <div>New: {report.summary.new}</div>
        <div>Removed: {report.summary.removed}</div>
      </div>

      <div className="differential-list">
        {functions.map((item, index) => {
          const difference = Number(item.difference || 0);
          const barWidth = Math.max(
            (Math.abs(difference) / maxDifference) * 100,
            1
          );

          return (
            <div className="differential-row" key={`${item.name}-${item.file}-${item.line}-${index}`}>
              <div className="differential-info">
                <strong>{item.name}</strong>
                <span>
                  {item.file}:{item.line}
                </span>
              </div>

              <div className="differential-bar-background">
                <div
                  className="differential-bar"
                  style={{
                    width: `${barWidth}%`,
                    backgroundColor:
                      statusColors[item.status] || "#9ca3af"
                  }}
                  title={`Baseline: ${item.baseline_time}s | Current: ${item.current_time}s`}
                />
              </div>

              <div className="differential-values">
                <span>
                  Difference: {difference >= 0 ? "+" : ""}
                  {difference.toFixed(6)} sec
                </span>
                <span>
                  Change: {Number(item.percentage_change || 0).toFixed(2)}%
                </span>
                <span style={{ color: statusColors[item.status] || "#9ca3af" }}>
                  {item.status}
                </span>
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}

export default DifferentialFlamegraph;