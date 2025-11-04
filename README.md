# 🛡️ Lightweight IDS (Intrusion Detection System)

A Flask-based lightweight intrusion detection system that monitors SSH logs, detects suspicious activity, and provides a live web dashboard.

## 🚀 Features
- Detects failed SSH logins and brute-force attempts.
- Live dashboard with auto-updating alerts.
- Persistent alert storage using SQLite.
- Visual statistics (total, SSH, brute-force).
- Designed for Raspberry Pi or small server deployment.

## 🧠 How it Works
1. **Log Reader** monitors `test.log` (or `/var/log/auth.log` in real deployments).
2. **Rule Engine** applies pattern-based detection.
3. **Flask App** displays alerts in a live dashboard.
4. **SQLite Database** stores historical data.

## 🧩 Tech Stack
- Python 3
- Flask
- SQLite
- HTML + JavaScript

## 🧰 Setup Instructions
```bash
git clone https://github.com/<yourusername>/Lightweight_IDS.git
cd Lightweight_IDS
pip install flask
python3 app.py
