const TYPE_COLOR = {
  Normal: "#22c55e",
  DoS: "#ef4444",
  Probe: "#f59e0b",
  R2L: "#f97316",
  U2R: "#dc2626",
};

export default function Timeline({ events }) {
  return (
    <div>
      <h3>Event Timeline</h3>
      <div className="timeline">
        {events.map((e, i) => (
          <div key={e.id} className="tl-item">
            <div
              className="tl-dot"
              style={{ background: e.is_anomaly ? "#ef4444" : TYPE_COLOR[e.attack_type] ?? "#6366f1" }}
              title={`${e.attack_type} | Risk: ${e.risk_score}`}
            />
            {i < events.length - 1 && <div className="tl-line" />}
          </div>
        ))}
      </div>
      <div className="tl-legend">
        {Object.entries(TYPE_COLOR).map(([k, v]) => (
          <span key={k}><span style={{ color: v }}>■</span> {k}</span>
        ))}
      </div>
    </div>
  );
}
