const LEVEL_COLOR = { LOW: "#22c55e", MEDIUM: "#f59e0b", HIGH: "#ef4444" };

export default function EventLog({ events }) {
  return (
    <div>
      <h3>Event Log</h3>
      <div className="event-log">
        {events.map((e) => (
          <div key={e.id} className={`log-row ${e.is_anomaly ? "anomaly" : ""}`}>
            <span className="log-time">{new Date(e.timestamp).toLocaleTimeString()}</span>
            <span className="log-type">{e.attack_type}</span>
            <span className="log-score" style={{ color: LEVEL_COLOR[e.risk_level] }}>
              {e.risk_score}
            </span>
            <span>{e.is_anomaly ? "⚠" : "✓"}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
