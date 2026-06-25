from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import random
from datetime import datetime
from report import generate_report

app = Flask(__name__)
CORS(app)

logs = []

# ✅ HOME ROUTE
@app.route("/")
def home():
    return "✅ NIDS ULTRA Backend Running"


# --------------------------
# ATTACK CLASSIFICATION
# --------------------------
def classify_attack(score):
    if score > 2000:
        return "DoS Attack"
    elif score > 800:
        return "Probe Attack"
    elif score > 300:
        return "R2L Attack"
    else:
        return "Normal"


# --------------------------
# ANALYSIS ENGINE
# --------------------------
def analyze(duration, src, dst):

    # Avoid division error
    if duration < 0:
        duration = 0

    score = (src + dst) / (duration + 1)

    # Label
    if score > 800:
        label = "Attack"
    elif score > 300:
        label = "Suspicious"
    else:
        label = "Normal"

    attack_type = classify_attack(score)

    confidence = min(100, round(score / 10, 2))

    # Fake IP
    ip = f"192.168.{random.randint(1,255)}.{random.randint(1,255)}"

    time = datetime.now().strftime("%H:%M:%S")

    summary = f"GenAI: {attack_type} pattern detected based on traffic behavior."

    log = {
        "time": time,
        "ip": ip,
        "label": label,
        "attack_type": attack_type,
        "score": round(score, 2),
        "confidence": confidence,
        "summary": summary
    }

    logs.append(log)

    return log


# --------------------------
# PREDICTION API
# --------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        duration = float(data.get("duration", 0))
        src = float(data.get("src_bytes", 0))
        dst = float(data.get("dst_bytes", 0))

        result = analyze(duration, src, dst)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# --------------------------
# 🤖 AI ASSISTANT
# --------------------------
@app.route("/ask", methods=["POST"])
def ask():
    try:
        q = request.json.get("question", "").lower()

        if "attack" in q:
            ans = "Attack occurs due to abnormal traffic spikes and packet flooding."
        elif "prevent" in q:
            ans = "Use firewall rules, IDS, rate limiting, and traffic filtering."
        elif "ddos" in q:
            ans = "DDoS attacks overwhelm servers using massive traffic requests."
        else:
            ans = "This system analyzes network traffic and detects anomalies using intelligent logic."

        return jsonify({"answer": ans})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# --------------------------
# 📄 REPORT DOWNLOAD
# --------------------------
@app.route("/report")
def report():
    try:
        if not logs:
            return jsonify({"message": "No logs available yet"}), 200

        file = generate_report(logs)

        return send_file(
            file,
            as_attachment=True,
            download_name="nids_report.txt"
        )

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# --------------------------
# RUN SERVER
# --------------------------
if __name__ == "__main__":
    app.run(debug=True)