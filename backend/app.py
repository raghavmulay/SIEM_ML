import uuid
from datetime import datetime, timezone

from flask import Flask, jsonify, request
from flask_cors import CORS

from engine.correlation import detect_pattern
from engine.incident_manager import process_incident
from engine.risk_engine import compute_risk
from ml.models import predict
from models.schemas import Event
from store import event_store

app = Flask(__name__)
CORS(app)


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    features = data.get("features", [0.0] * 10)

    is_anomaly, attack_type = predict(features)
    risk_score, risk_level = compute_risk(is_anomaly, attack_type)

    event = Event(
        id=str(uuid.uuid4())[:8],
        timestamp=datetime.now(timezone.utc).isoformat(),
        features=features,
        is_anomaly=bool(is_anomaly),
        attack_type=attack_type,
        risk_score=risk_score,
        risk_level=risk_level,
    )

    pattern = detect_pattern(event)
    event_store.append_event(event)
    incident = process_incident(pattern, event)

    return jsonify({
        "event": {
            "id": event.id,
            "timestamp": event.timestamp,
            "is_anomaly": event.is_anomaly,
            "attack_type": event.attack_type,
            "risk_score": event.risk_score,
            "risk_level": event.risk_level,
        },
        "incident": incident,
        "active_incidents": [
            {
                "id": i.id, "type": i.type, "severity": i.severity,
                "event_count": i.event_count, "start_time": i.start_time,
                "end_time": i.end_time, "status": i.status,
            }
            for i in event_store.get_active_incidents()
        ],
        "risk_history": event_store.get_risk_history(),
    })


@app.route("/events", methods=["GET"])
def get_events():
    return jsonify([
        {
            "id": e.id, "timestamp": e.timestamp, "is_anomaly": e.is_anomaly,
            "attack_type": e.attack_type, "risk_score": e.risk_score, "risk_level": e.risk_level,
        }
        for e in event_store.get_all_events()
    ])


@app.route("/incidents", methods=["GET"])
def get_incidents():
    return jsonify([
        {
            "id": i.id, "type": i.type, "severity": i.severity,
            "event_count": i.event_count, "start_time": i.start_time,
            "end_time": i.end_time, "status": i.status,
        }
        for i in event_store.get_active_incidents()
    ])


@app.route("/incidents/<incident_id>/close", methods=["POST"])
def close_incident(incident_id):
    for inc in event_store.incidents:
        if inc.id == incident_id:
            inc.status = "CLOSED"
            return jsonify({"status": "closed"})
    return jsonify({"error": "not found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
