from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class Host(BaseModel):
    host_id: str
    ip: str
    hostname: str
    os: str
    services: List[str]
    vulnerabilities: List[str]

class Environment(BaseModel):
    hosts: List[Host]

class Event(BaseModel):
    timestamp: float
    event_type: str
    actor: str
    action: str
    target: Optional[str]
    details: Dict[str, Any]
    mitre_id: Optional[str] = None

class SimulationResponse(BaseModel):
    run_id: str
    status: str
    total_events: int
    red_actions: int
    blue_actions: int

class SimulationResult(BaseModel):
    run_id: str
    events: List[Event]
    stats: Dict[str, Any]
