import numpy as np
from typing import List, Dict, Any

class CyberBERTScorer:
    def __init__(self):
        self.initialized = True
    
    def score_log(self, log_entry: Dict[str, Any]) -> float:
        threat_keywords = ["failed", "unauthorized", "denied", "blocked", "malicious", "suspicious"]
        
        log_text = str(log_entry).lower()
        
        score = 0.0
        for keyword in threat_keywords:
            if keyword in log_text:
                score += 0.2
        
        score = min(score, 1.0)
        
        return score
    
    def score_banner(self, banner: str) -> Dict[str, Any]:
        vuln_indicators = ["outdated", "vulnerable", "unpatched", "exploit"]
        
        banner_lower = banner.lower()
        
        vuln_score = 0.0
        for indicator in vuln_indicators:
            if indicator in banner_lower:
                vuln_score += 0.25
        
        vuln_score = min(vuln_score, 1.0)
        
        return {
            "vulnerability_score": vuln_score,
            "confidence": 0.7 + (vuln_score * 0.3)
        }
