
import React from "react";
import Flamegraph from "./Flamegraph";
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
      </main>

      <footer>
        TachyonPulse | Async & Thread Profiling
      </footer>
    </div>
  );
}

export default App;
