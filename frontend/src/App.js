import { useEffect, useRef, useState } from "react";
import IncidentPanel from "./components/IncidentPanel";
import RiskGauge from "./components/RiskGauge";
import Timeline from "./components/Timeline";
import EventLog from "./components/EventLog";
import RiskChart from "./components/RiskChart";
import "./App.css";

const API = "http://localhost:5000";
const FEATURES_COUNT = 10;

function randomFeatures() {
  const roll = Math.random();
  // 30% chance of suspicious/attack pattern
  const base = roll > 0.7 ? 0.6 : 0.1;
  return Array.from({ length: FEATURES_COUNT }, () =>
    Math.min(1, base + Math.random() * 0.4)
  );
}

export default function App() {
  const [events, setEvents] = useState([]);
  const [incidents, setIncidents] = useState([]);
  const [riskHistory, setRiskHistory] = useState([]);
  const [latestEvent, setLatestEvent] = useState(null);
  const [running, setRunning] = useState(true);
  const intervalRef = useRef(null);

  async function analyze() {
    try {
      const res = await fetch(`${API}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ features: randomFeatures() }),
      });
      const data = await res.json();
      setLatestEvent(data.event);
      setEvents((prev) => [data.event, ...prev].slice(0, 100));
      setIncidents(data.active_incidents);
      setRiskHistory(data.risk_history);
    } catch (e) {
      console.error("Backend unreachable", e);
    }
  }

  useEffect(() => {
    if (running) {
      analyze();
      intervalRef.current = setInterval(analyze, 3000);
    } else {
      clearInterval(intervalRef.current);
    }
    return () => clearInterval(intervalRef.current);
  }, [running]);

  async function closeIncident(id) {
    await fetch(`${API}/incidents/${id}/close`, { method: "POST" });
    setIncidents((prev) => prev.filter((i) => i.id !== id));
  }

  return (
    <div className="app">
      <header className="header">
        <span className="header-title">⚡ SIEM Intelligence Platform</span>
        <div className="header-controls">
          <span className={`status-dot ${running ? "green" : "red"}`} />
          <span>{running ? "LIVE" : "PAUSED"}</span>
          <button onClick={() => setRunning((r) => !r)}>
            {running ? "Pause" : "Resume"}
          </button>
        </div>
      </header>

      <div className="grid">
        <div className="card span-1">
          <RiskGauge event={latestEvent} />
        </div>
        <div className="card span-2">
          <RiskChart data={riskHistory} />
        </div>
        <div className="card span-3">
          <IncidentPanel incidents={incidents} onClose={closeIncident} />
        </div>
        <div className="card span-2">
          <Timeline events={events.slice(0, 30)} />
        </div>
        <div className="card span-1">
          <EventLog events={events.slice(0, 20)} />
        </div>
      </div>
    </div>
  );
}
