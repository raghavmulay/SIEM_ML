const SEV_COLOR = { CRITICAL: "#dc2626", HIGH: "#f97316", MEDIUM: "#f59e0b", LOW: "#22c55e" };

export default function IncidentPanel({ incidents, onClose }) {
  return (
    <div>
      <h3>Active Incidents <span className="badge">{incidents.length}</span></h3>
      {incidents.length === 0 ? (
        <p className="muted">No active incidents</p>
      ) : (
        <div className="incident-list">
          {incidents.map((inc) => (
            <div key={inc.id} className="incident-card" style={{ borderLeft: `3px solid ${SEV_COLOR[inc.severity]}` }}>
              <div className="inc-header">
                <span className="inc-type">{inc.type}</span>
                <span className="inc-sev" style={{ color: SEV_COLOR[inc.severity] }}>{inc.severity}</span>
              </div>
              <div className="inc-meta">
                <span>{inc.event_count} events</span>
                <span>{new Date(inc.start_time).toLocaleTimeString()}</span>
                <button className="close-btn" onClick={() => onClose(inc.id)}>Close</button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
