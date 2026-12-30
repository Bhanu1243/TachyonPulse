import React from "react";
import Flamegraph from "./Flamegraph";
import DifferentialFlamegraph from "./DifferentialFlamegraph";
import "./App.css";
function App() {
  return (
    <div className="app">
      <header className="dashboard-header">
        <h1>⚡ TachyonPulse</h1>
        <p>Zero-Overhead Production Async & Thread Profiler</p>
        <span>Real-Time Performance Monitoring</span>
      </header>

      <main>
        <Flamegraph />
        <DifferentialFlamegraph />
      </main>

      <footer>
        TachyonPulse | Async & Thread Profiling
      </footer>
    </div>
  );
}

export default App;