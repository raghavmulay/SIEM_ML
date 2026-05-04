from store import event_store

WINDOW = 10


def _attack_types(events):
    return [e.attack_type for e in events]


def _anomaly_flags(events):
    return [e.is_anomaly for e in events]


def detect_pattern(current_event) -> str | None:
    recent = event_store.get_recent_events(WINDOW)
    all_events = recent + [current_event]
    types = _attack_types(all_events)
    anomalies = _anomaly_flags(all_events)

    # Rule 1: Escalation — Normal → Probe → any attack
    if len(types) >= 4:
        last4 = types[-4:]
        if last4[0] == "Normal" and last4[1] in ("Probe", "R2L") and last4[2] in ("Probe", "R2L", "DoS") and last4[3] in ("DoS", "U2R", "R2L"):
            return "Multi-Stage Attack"

    # Rule 2: Anomaly burst — 4+ anomalies in last 6 events
    if len(anomalies) >= 6 and sum(anomalies[-6:]) >= 4:
        return "Anomaly Burst"

    # Rule 3: Persistent threat — same non-Normal attack 3+ times in last 5
    if len(types) >= 5:
        last5 = types[-5:]
        for attack in ("DoS", "Probe", "R2L", "U2R"):
            if last5.count(attack) >= 3:
                return "Persistent Threat"

    return None
