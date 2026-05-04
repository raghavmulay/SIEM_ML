import { AreaChart, Area, XAxis, YAxis, Tooltip, ReferenceLine, ResponsiveContainer } from "recharts";

export default function RiskChart({ data }) {
  const chartData = data.map((d, i) => ({
    t: i,
    score: d.score,
    level: d.level,
  }));

  return (
    <div>
      <h3>Risk Score History</h3>
      <ResponsiveContainer width="100%" height={160}>
        <AreaChart data={chartData}>
          <defs>
            <linearGradient id="riskGrad" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#6366f1" stopOpacity={0.6} />
              <stop offset="95%" stopColor="#6366f1" stopOpacity={0} />
            </linearGradient>
          </defs>
          <XAxis dataKey="t" hide />
          <YAxis domain={[0, 100]} tick={{ fill: "#94a3b8", fontSize: 11 }} />
          <Tooltip
            contentStyle={{ background: "#1e293b", border: "none", fontSize: 12 }}
            formatter={(v) => [`${v}`, "Risk"]}
          />
          <ReferenceLine y={30} stroke="#22c55e" strokeDasharray="3 3" />
          <ReferenceLine y={65} stroke="#f59e0b" strokeDasharray="3 3" />
          <Area type="monotone" dataKey="score" stroke="#6366f1" fill="url(#riskGrad)" dot={false} />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  );
}
