# log_reader.py
import time
from rule_engine import check_rules

def follow(file, callback):
    print("[DEBUG] follow() started — now watching test.log for new lines")
    file.seek(0, 2)  # Move to end of file
    while True:
        line = file.readline()
        if not line:
            time.sleep(0.5)
            continue
        print(f"[DEBUG] New line detected: {line.strip()}")
        alerts = check_rules(line)
        if alerts:
            callback(alerts)

