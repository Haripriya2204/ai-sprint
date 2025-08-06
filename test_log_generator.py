import time
import random
import argparse
import os

def generate_log_line(anomaly_rate=0.1):
    normal_logs = [
        "INFO: Service started successfully.",
        "INFO: Health check passed.",
        "INFO: Processing request.",
        "INFO: Deployment finished successfully.",
    ]
    anomaly_logs = [
        "ERROR: Out of memory exception.",
        "ERROR: Database connection failed.",
        "WARNING: High CPU usage detected.",
        "FAILURE: Service crashed unexpectedly.",
        "EXCEPTION: Null pointer dereference.",
        "TRACEBACK: File \"main.py\", line 42, in <module>",
    ]
    if random.random() < anomaly_rate:
        return random.choice(anomaly_logs)
    else:
        return random.choice(normal_logs)

def main():
    parser = argparse.ArgumentParser(description="Test Log Generator")
    parser.add_argument('--log-file', type=str, default="backend/logs.txt", help="Path to log file")
    parser.add_argument('--interval', type=float, default=2.0, help="Seconds between log entries")
    parser.add_argument('--anomaly-rate', type=float, default=0.1, help="Probability of anomaly per log entry")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.log_file), exist_ok=True)
    print(f"Writing logs to {args.log_file} (Ctrl+C to stop)...")
    while True:
        line = generate_log_line(args.anomaly_rate)
        with open(args.log_file, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {line}\n")
        time.sleep(args.interval)

if __name__ == "__main__":
    main()
