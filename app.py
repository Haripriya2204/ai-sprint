from flask import Flask, request, jsonify, Response
import os
import time
from threading import Lock
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This will allow all origins. For production, restrict as needed.
LOG_FILE = os.getenv("LOG_FILE", "backend/logs.txt")
log_lock = Lock()

status = {
    "deployment": "healthy",
    "last_action": "none",
    "timestamp": time.time()
}

def write_log(message):
    with log_lock:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {message}\n")

@app.route("/deploy", methods=["POST"])
def deploy():
    status["deployment"] = "deploying"
    status["last_action"] = "deploy"
    status["timestamp"] = time.time()
    write_log("INFO: Deployment started.")
    time.sleep(1)
    write_log("INFO: Deployment finished successfully.")
    status["deployment"] = "healthy"
    return jsonify({"result": "Deployment completed."})

@app.route("/error", methods=["POST"])
def trigger_error():
    status["deployment"] = "error"
    status["last_action"] = "error"
    status["timestamp"] = time.time()
    write_log("ERROR: Simulated deployment failure.")
    return jsonify({"result": "Error triggered."})

@app.route("/status", methods=["GET"])
def get_status():
    return jsonify(status)

@app.route("/logs", methods=["GET"])
def get_logs():
    def generate():
        with log_lock:
            if os.path.exists(LOG_FILE):
                with open(LOG_FILE, "r", encoding="utf-8") as f:
                    for line in f:
                        yield line
    return Response(generate(), mimetype="text/plain")

if __name__ == "__main__":
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    app.run(host="0.0.0.0", port=5000, debug=True)
