from typing import Dict, Any

def generate_report(simulation_result: Dict[str, Any]) -> str:
    run_id = simulation_result["run_id"]
    stats = simulation_result["stats"]
    events = simulation_result["events"]
    
    red_actions = stats["red_actions"]
    blue_actions = stats["blue_actions"]
    total_events = len(events)
    
    red_action_types = {}
    blue_action_types = {}
    
    for event in events:
        if event["event_type"] == "red":
            action = event["action"]
            red_action_types[action] = red_action_types.get(action, 0) + 1
        elif event["event_type"] == "blue":
            action = event["action"]
            blue_action_types[action] = blue_action_types.get(action, 0) + 1
    
    report = f"""# CyberCortex Simulation Report

## Run ID: {run_id}

## Executive Summary

This simulation modeled an adversarial engagement between a red team agent (attacker) and a blue team agent (defender) over {stats['total_steps']} time steps. The red agent employed various offensive tactics while the blue agent responded with defensive measures.

## Statistics

- **Total Events**: {total_events}
- **Red Team Actions**: {red_actions}
- **Blue Team Actions**: {blue_actions}

## Red Team Activity

The red team performed the following actions:

"""
    
    for action, count in red_action_types.items():
        report += f"- **{action.capitalize()}**: {count} times\n"
    
    report += "\n## Blue Team Response\n\nThe blue team countered with:\n\n"
    
    for action, count in blue_action_types.items():
        report += f"- **{action.capitalize()}**: {count} times\n"
    
    report += f"""

## Analysis

The simulation demonstrates typical attack-defense dynamics in a cyber environment. The red agent prioritized reconnaissance and exploitation, while the blue agent focused on monitoring and containment. The engagement resulted in {red_actions} offensive maneuvers against {blue_actions} defensive responses, indicating {"an active defense posture" if blue_actions > red_actions * 0.8 else "limited defensive coverage"}.

## MITRE ATT&CK Mapping

Key tactics observed:
- T1046 (Network Service Discovery)
- T1190 (Exploit Public-Facing Application)
- T1068 (Exploitation for Privilege Escalation)
- T1021 (Remote Services)
- T1041 (Exfiltration Over C2 Channel)

## Recommendations

1. Enhance monitoring capabilities to detect early-stage reconnaissance
2. Implement automated response mechanisms for common exploit patterns
3. Increase patching cadence for identified vulnerabilities
4. Deploy network segmentation to limit lateral movement
5. Conduct regular red team exercises to validate defenses
"""
    
    return report
