# detector/rule_engine.py
import re

def detect_suspicious_activity(log_line):
    rules = {
        "Failed SSH login": r"Failed password for invalid user",
        "Possible Port Scan": r"nmap",
        "Root Login": r"Accepted password for root",
    }

    alerts = []
    for rule_name, pattern in rules.items():
        if re.search(pattern, log_line):
            alerts.append(rule_name)
    return alerts
