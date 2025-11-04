# detector/alert_manager.py
from queue import Queue

# Shared alert queue between detection backend and Flask
alert_queue = Queue()

def push_alert(alert):
    """Push new alert into the shared queue."""
    alert_queue.put(alert)

def get_alerts():
    """Fetch all pending alerts from the queue."""
    alerts = []
    while not alert_queue.empty():
        alerts.append(alert_queue.get())
    return alerts
