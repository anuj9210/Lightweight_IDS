# rule_engine.py
import re
import time
from collections import defaultdict, deque

# Store failed login attempts by IP
failed_attempts = defaultdict(lambda: deque())

# Thresholds
THRESHOLD_COUNT = 5       # Number of failed attempts
THRESHOLD_WINDOW = 60     # Time window in seconds

def check_rules(log_line):
    alerts = []

    # Rule 1: Detect failed SSH login attempt
    if "Failed password" in log_line:
        ip_match = re.search(r'from ([\d.]+)', log_line)
        if ip_match:
            ip = ip_match.group(1)
        else:
            ip = "unknown"

        now = time.time()
        failed_attempts[ip].append(now)

        # Clean up old timestamps (keep only recent 60s)
        while failed_attempts[ip] and now - failed_attempts[ip][0] > THRESHOLD_WINDOW:
            failed_attempts[ip].popleft()

        # If more than threshold within window — raise brute-force alert
        if len(failed_attempts[ip]) >= THRESHOLD_COUNT:
            alerts.append(f"🔥 Brute-force attack detected from IP {ip} ({len(failed_attempts[ip])} failed attempts in {THRESHOLD_WINDOW}s)")

        # Always log single failed login too
        alerts.append(f"Suspicious SSH login attempt detected from {ip}")

    return alerts

