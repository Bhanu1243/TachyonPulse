
import React, { useEffect, useRef, useState } from "react";
import * as d3 from "d3";

function Flamegraph() {
  const svgRef = useRef(null);
  const [status, setStatus] = useState("Loading profiling hierarchy...");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/flamegraph-hierarchy")
      .then(response => {
        if (!response.ok) {
          throw new Error("Unable to fetch hierarchy");
        }
        return response.json();
      })
      .then(data => {
        if (!data || !data.name) {
          throw new Error("Invalid hierarchy data");
        }

        setStatus("Live function hierarchy loaded successfully");

        const width = 1000;
        const height = 420;

        const root = d3.hierarchy(data)
          .sum(d => d.value || 0)
          .sort((a, b) => b.value - a.value);

        d3.partition()
          .size([width, height])(root);

        const svg = d3.select(svgRef.current);

        svg.selectAll("*").remove();

        const color = d3.scaleOrdinal(d3.schemeTableau10);

        const nodes = root.descendants()
          .filter(d => d.depth > 0);

        const groups = svg.selectAll("g")
          .data(nodes)
          .join("g")
          .attr("transform", d => `translate(${d.x0},${height - d.y1})`);

        groups.append("rect")
          .attr("width", d => Math.max(0, d.x1 - d.x0 - 2))
          .attr("height", d => Math.max(0, d.y1 - d.y0 - 2))
          .attr("fill", d => color(d.data.name))
          .attr("rx", 3);

        groups.append("text")
          .attr("x", 6)
          .attr("y", 18)
          .text(d => d.data.name)
          .attr("fill", "white")
          .style("font-size", "12px");

        groups.append("title")
          .text(d =>
            `${d.data.name} | ${d.data.file || ""} | ` +
            `Line: ${d.data.line || ""} | ` +
            `Calls: ${d.data.calls || 0} | ` +
            `Time: ${(d.data.value || 0).toFixed(6)} sec`
          );
      })
      .catch(error => {
        setStatus("Error: " + error.message);
      });
  }, []);

  return (
    <div className="flamegraph-container">
      <h2>⚡ TachyonPulse Flamegraph</h2>
      <p>{status}</p>

      <svg
        ref={svgRef}
        viewBox="0 0 1000 420"
        width="100%"
        role="img"
        aria-label="Nested function execution flamegraph"
      />
    </div>
  );
}

export default Flamegraph;
