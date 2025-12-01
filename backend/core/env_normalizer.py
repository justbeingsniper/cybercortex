from core.schemas import Environment, Host
from typing import Dict, Any, List

def normalize_environment(data: Dict[str, Any]) -> Environment:
    hosts = []
    ground_truth = data["ground_truth"]
    cve_feed = data["cve_feed"]
    
    cve_map = {cve["cve_id"]: cve for cve in cve_feed}
    
    for host_data in ground_truth["hosts"]:
        vulns = []
        for vuln_id in host_data.get("vulnerabilities", []):
            if vuln_id in cve_map:
                vulns.append(vuln_id)
        
        host = Host(
            host_id=host_data["host_id"],
            ip=host_data["ip"],
            hostname=host_data["hostname"],
            os=host_data["os"],
            services=host_data["services"],
            vulnerabilities=vulns
        )
        hosts.append(host)
    
    return Environment(hosts=hosts)
