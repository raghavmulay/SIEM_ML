from store import event_store

WEIGHTS = {"anomaly": 0.40, "frequency": 0.35, "pattern": 0.25}
WINDOW = 10


def _pattern_intensity(recent):
    if len(recent) < 3:
        return 0.0
    attack_streak = 0
    max_streak = 0
    for e in recent:
        if e.attack_type != "Normal":
            attack_streak += 1
            max_streak = max(max_streak, attack_streak)
        else:
            attack_streak = 0
    return min(max_streak / WINDOW, 1.0)


def compute_risk(is_anomaly: bool, attack_type: str) -> tuple[int, str]:
    recent = event_store.get_recent_events(WINDOW)

    anomaly_count = sum(1 for e in recent if e.is_anomaly) + (1 if is_anomaly else 0)
    attack_count = sum(1 for e in recent if e.attack_type != "Normal") + (1 if attack_type != "Normal" else 0)
    total = len(recent) + 1

    anomaly_ratio = anomaly_count / total
    attack_ratio = attack_count / total
    pattern_score = _pattern_intensity(recent)

    score = int((
        WEIGHTS["anomaly"] * anomaly_ratio +
        WEIGHTS["frequency"] * attack_ratio +
        WEIGHTS["pattern"] * pattern_score
    ) * 100)

    score = max(0, min(100, score))

    if score <= 30:
        level = "LOW"
    elif score <= 65:
        level = "MEDIUM"
    else:
        level = "HIGH"

    return score, level
