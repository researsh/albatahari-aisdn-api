from flask import Flask, request, jsonify
from flask_cors import CORS
import time, uuid

app = Flask(__name__)
# Allow your site; during testing you can leave "*"
CORS(app, resources={r"/api/*": {"origins": "*"}})

RUNS = {}

@app.post("/api/start")
def start():
    data = request.get_json(silent=True) or {}
    run_id = str(uuid.uuid4())
    # Simulate an experiment run (replace with your real logic later)
    RUNS[run_id] = {
        "status": "running",
        "inputs": {"cap": data.get("cap", 700), "duration": data.get("duration", 30)}
    }
    # Tiny wait to mimic work
    time.sleep(1)
    RUNS[run_id]["status"] = "done"
    RUNS[run_id]["metrics"] = {
        "latency_ms": {"baseline": 150, "ai": 50},
        "jitter_ms": {"baseline": 80, "ai": 20},
        "loss_pct": {"baseline": 9, "ai": 1},
        "throughput_stability": {"baseline": 55, "ai": 90}
    }
    return jsonify({"run_id": run_id})

@app.get("/api/status/<run_id>")
def status(run_id):
    return jsonify(RUNS.get(run_id, {"status": "unknown"}))

@app.get("/api/metrics/<run_id>")
def metrics(run_id):
    return jsonify(RUNS.get(run_id, {"status": "unknown"}))

if __name__ == "__main__":
    # Railway sets PORT env var; fallback to 5000 locally
    import os
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
