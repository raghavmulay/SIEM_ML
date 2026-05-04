from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Event:
    id: str
    timestamp: str
    features: dict
    is_anomaly: bool
    attack_type: str
    risk_score: int
    risk_level: str


@dataclass
class Incident:
    id: str
    type: str
    event_ids: list = field(default_factory=list)
    start_time: str = ""
    end_time: str = ""
    severity: str = "LOW"
    event_count: int = 0
    status: str = "OPEN"
