from collections import deque

MAX_EVENTS = 200
MAX_INCIDENTS = 50

events = deque(maxlen=MAX_EVENTS)
incidents = deque(maxlen=MAX_INCIDENTS)
risk_history = deque(maxlen=50)


def append_event(event):
    events.append(event)
    risk_history.append({"timestamp": event.timestamp, "score": event.risk_score, "level": event.risk_level})


def get_recent_events(n=10):
    return list(events)[-n:]


def append_incident(incident):
    incidents.append(incident)


def get_active_incidents():
    return [i for i in incidents if i.status == "OPEN"]


def get_all_events():
    return list(events)


def get_risk_history():
    return list(risk_history)
