from flask import Flask, render_template, jsonify
import threading
from log_reader import follow
from database import init_db, insert_alert, fetch_alerts

app = Flask(__name__)
alerts = []

def handle_alerts(new_alerts):
    for alert in new_alerts:
        print(f"[ALERT] {alert}")
        alerts.append(alert)

        # Extract IP if present
        ip = None
        for word in alert.split():
            if word.count('.') == 3:
                ip = word
                break

        # Categorize alert type
        alert_type = "Brute Force" if "Brute-force" in alert else "SSH"
        insert_alert(alert, ip, alert_type)

def start_log_monitor():
    with open("/home/anuj/Lightweight_IDS/test.log", "r") as logfile:
        follow(logfile, handle_alerts)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/alerts")
def get_alerts():
    return jsonify(alerts)

@app.route("/history")
def get_history():
    rows = fetch_alerts()
    data = [
        {"timestamp": r[0], "message": r[1], "ip": r[2], "type": r[3]}
        for r in rows
    ]
    return jsonify(data)

if __name__ == "__main__":
    init_db()
    print("[INFO] Database initialized.")
    print("[INFO] Starting Lightweight IDS...")
    thread = threading.Thread(target=start_log_monitor, daemon=True)
    thread.start()
    print(f"[INFO] Thread alive? {thread.is_alive()}")
    app.run(host="0.0.0.0", port=5000, threaded=True)

