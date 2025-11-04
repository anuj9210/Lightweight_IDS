# database.py
import sqlite3
from datetime import datetime

DB_NAME = "alerts.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            alert_message TEXT,
            ip TEXT,
            alert_type TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_alert(alert_message, ip=None, alert_type="General"):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("INSERT INTO alerts (timestamp, alert_message, ip, alert_type) VALUES (?, ?, ?, ?)",
                   (timestamp, alert_message, ip, alert_type))
    conn.commit()
    conn.close()

def fetch_alerts():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, alert_message, ip, alert_type FROM alerts ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows
