import uuid
from models.schemas import Incident
from store import event_store

SEVERITY_MAP = {
    "Multi-Stage Attack": "CRITICAL",
    "Anomaly Burst": "HIGH",
    "Persistent Threat": "HIGH",
}


def process_incident(pattern: str | None, event) -> dict | None:
    if pattern is None:
        return None

    active = event_store.get_active_incidents()

    # Extend existing open incident of same type
    for inc in active:
        if inc.type == pattern:
            inc.event_ids.append(event.id)
            inc.event_count += 1
            inc.end_time = event.timestamp
            return _serialize(inc)

    # Create new incident
    inc = Incident(
        id=str(uuid.uuid4())[:8],
        type=pattern,
        event_ids=[event.id],
        start_time=event.timestamp,
        end_time=event.timestamp,
        severity=SEVERITY_MAP.get(pattern, "MEDIUM"),
        event_count=1,
        status="OPEN",
    )
    event_store.append_incident(inc)
    return _serialize(inc)


def _serialize(inc: Incident) -> dict:
    return {
        "id": inc.id,
        "type": inc.type,
        "severity": inc.severity,
        "event_count": inc.event_count,
        "start_time": inc.start_time,
        "end_time": inc.end_time,
        "status": inc.status,
    }
