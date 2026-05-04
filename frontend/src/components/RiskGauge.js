const COLORS = { LOW: "#22c55e", MEDIUM: "#f59e0b", HIGH: "#ef4444" };

export default function RiskGauge({ event }) {
  const score = event?.risk_score ?? 0;
  const level = event?.risk_level ?? "LOW";
  const color = COLORS[level];
  const angle = (score / 100) * 180 - 90;

  return (
    <div className="gauge-wrap">
      <h3>Risk Score</h3>
      <svg viewBox="0 0 200 110" width="200">
        <path d="M10,100 A90,90 0 0,1 190,100" fill="none" stroke="#1e293b" strokeWidth="18" />
        <path
          d="M10,100 A90,90 0 0,1 190,100"
          fill="none"
          stroke={color}
          strokeWidth="18"
          strokeDasharray={`${(score / 100) * 283} 283`}
        />
        <line
          x1="100" y1="100"
          x2={100 + 70 * Math.cos(((angle - 90) * Math.PI) / 180)}
          y2={100 + 70 * Math.sin(((angle - 90) * Math.PI) / 180)}
          stroke="white" strokeWidth="2"
        />
        <text x="100" y="95" textAnchor="middle" fill={color} fontSize="22" fontWeight="bold">
          {score}
        </text>
      </svg>
      <div className="risk-badge" style={{ background: color }}>{level}</div>
      {event && (
        <div className="gauge-detail">
          <span>{event.attack_type}</span>
          <span>{event.is_anomaly ? "⚠ Anomaly" : "✓ Normal"}</span>
        </div>
      )}
    </div>
  );
}
