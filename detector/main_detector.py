# detector/main_detector.py
import sys
import threading
from detector.log_reader import read_logs
from detector.rule_engine import detect_suspicious_activity
from detector.alert_manager import push_alert

def start_detection(log_path="/var/log/auth.log"):
    print(f"[*] Monitoring log file: {log_path}")
    for log_line in read_logs(log_path):
        alerts = detect_suspicious_activity(log_line)
        if alerts:
            for alert in alerts:
                alert_data = {
                    "type": alert,
                    "log": log_line.strip()
                }
                push_alert(alert_data)
                print(f"[!] ALERT: {alert} -> {log_line.strip()}")  # optional log

def start_background_detection(log_path="/var/log/auth.log"):
    """Run detection in a background thread (used by Flask)."""
    thread = threading.Thread(target=start_detection, args=(log_path,), daemon=True)
    thread.start()


