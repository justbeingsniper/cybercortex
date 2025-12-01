from core.schemas import Event, Environment
from typing import List, Tuple
import time
import random

def simulate_events(env: Environment, red_policy, blue_policy, num_steps: int = 20) -> Tuple[List[Event], dict]:
    events = []
    red_action_count = 0
    blue_action_count = 0
    
    red_state = {"current_host": None, "compromised": [], "step": 0}
    blue_state = {"alerts": [], "blocks": [], "step": 0}
    
    for step in range(num_steps):
        timestamp = time.time() + step
        
        red_obs = _build_red_obs(env, red_state)
        red_action_idx = red_policy.select_action(red_obs)
        red_action = _decode_red_action(red_action_idx, env, red_state)
        
        if red_action:
            events.append(Event(
                timestamp=timestamp,
                event_type="red",
                actor="red_agent",
                action=red_action["type"],
                target=red_action.get("target"),
                details=red_action
            ))
            red_action_count += 1
            _update_red_state(red_state, red_action)
        
        blue_obs = _build_blue_obs(env, blue_state, events)
        blue_action_idx = blue_policy.select_action(blue_obs)
        blue_action = _decode_blue_action(blue_action_idx, env, blue_state)
        
        if blue_action:
            events.append(Event(
                timestamp=timestamp + 0.5,
                event_type="blue",
                actor="blue_agent",
                action=blue_action["type"],
                target=blue_action.get("target"),
                details=blue_action
            ))
            blue_action_count += 1
            _update_blue_state(blue_state, blue_action)
        
        red_state["step"] = step
        blue_state["step"] = step
    
    stats = {
        "red_actions": red_action_count,
        "blue_actions": blue_action_count,
        "total_steps": num_steps
    }
    
    return events, stats

def _build_red_obs(env: Environment, state: dict) -> List[float]:
    obs = [
        float(len(env.hosts)),
        float(len(state["compromised"])),
        float(state["step"])
    ]
    return obs

def _build_blue_obs(env: Environment, state: dict, events: List[Event]) -> List[float]:
    recent_red = sum(1 for e in events[-5:] if e.event_type == "red")
    obs = [
        float(len(env.hosts)),
        float(len(state["alerts"])),
        float(recent_red),
        float(state["step"])
    ]
    return obs

def _decode_red_action(action_idx: int, env: Environment, state: dict) -> dict:
    action_types = ["scan", "exploit", "escalate", "lateral_move", "exfiltrate"]
    action_type = action_types[action_idx % len(action_types)]
    
    if not env.hosts:
        return None
    
    if not state["current_host"] and action_type != "scan":
        action_type = "scan"
    
    target_host = random.choice(env.hosts).host_id
    
    return {
        "type": action_type,
        "target": target_host,
        "success": random.random() > 0.3
    }

def _decode_blue_action(action_idx: int, env: Environment, state: dict) -> dict:
    action_types = ["monitor", "block", "isolate", "patch"]
    action_type = action_types[action_idx % len(action_types)]
    
    if not env.hosts:
        return None
    
    target_host = random.choice(env.hosts).host_id
    
    return {
        "type": action_type,
        "target": target_host,
        "success": random.random() > 0.2
    }

def _update_red_state(state: dict, action: dict):
    if action["success"]:
        if action["type"] == "scan":
            state["current_host"] = action["target"]
        elif action["type"] == "exploit":
            if action["target"] not in state["compromised"]:
                state["compromised"].append(action["target"])

def _update_blue_state(state: dict, action: dict):
    if action["success"]:
        if action["type"] == "block":
            state["blocks"].append(action["target"])
        elif action["type"] == "monitor":
            state["alerts"].append(action["target"])
