import time
import os
from log_parser import detect_anomalies
from notify import send_slack_notification
from github_issues import create_github_issue

LOG_FILE = os.getenv("LOG_FILE", "backend/logs.txt")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 10))  # seconds


def read_logs(log_file):
    if not os.path.exists(log_file):
        return []
    with open(log_file, "r", encoding="utf-8") as f:
        return f.readlines()

def main():
    print("[Agent] Starting Autonomous DevOps Agent...")
    seen_anomalies = set()
    while True:
        logs = read_logs(LOG_FILE)
        anomalies = detect_anomalies(logs)
        for anomaly in anomalies:
            anomaly_id = f"{anomaly['line']}:{anomaly['message']}"
            if anomaly_id not in seen_anomalies:
                msg = f"[Anomaly Detected] Line {anomaly['line']}: {anomaly['message']}"
                print(msg)
                send_slack_notification(msg)
                create_github_issue(
                    title="DevOps Anomaly Detected",
                    body=f"Log anomaly detected at line {anomaly['line']}:\n{anomaly['message']}"
                )
                seen_anomalies.add(anomaly_id)
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    main()
