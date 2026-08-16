"""Budget Tracker demo — DA-3 project."""

from datetime import datetime, timedelta
import random

from flask import Flask, jsonify, render_template

app = Flask(__name__)

BUDGET = {"api_calls": 50_000, "data_transfer_gb": 120}
DAILY_AVG = {"api_calls": 1_400, "data_transfer_gb": 3.2}


def demo_data():
    days = max(datetime.utcnow().day, 1)
    usage = {k: round(v * days * random.uniform(0.95, 1.05), 1) for k, v in DAILY_AVG.items()}

    spikes = []
    for metric in random.sample(list(DAILY_AVG), k=1):
        extra = DAILY_AVG[metric] * random.uniform(1.5, 2.8)
        usage[metric] = round(usage[metric] + extra, 1)
        mult = round(extra / DAILY_AVG[metric], 1)
        sev = "high" if mult >= 2 else "medium" if mult >= 1.5 else "low"
        spikes.append({"metric": metric.replace("_", " "), "mult": mult, "severity": sev})

    budget = []
    for k, limit in BUDGET.items():
        used = usage[k]
        pct = round(used / limit * 100, 1)
        budget.append({
            "metric": k.replace("_", " ").title(),
            "used": used, "limit": limit, "pct": pct,
            "status": "over" if pct > 100 else "warn" if pct >= 80 else "ok",
        })

    pattern = []
    for i in range(6, -1, -1):
        d = datetime.utcnow() - timedelta(days=i)
        pattern.append({
            "day": "Today" if i == 0 else d.strftime("%a"),
            "calls": round(DAILY_AVG["api_calls"] * random.uniform(0.9, 1.1)),
        })

    return {"budget": budget, "spikes": spikes, "pattern": pattern}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/status")
def status():
    return jsonify(demo_data())


if __name__ == "__main__":
    print("\n  DA-3 Demo — Budget Tracker for Usage-Based Billing API")
    print("  Running at http://0.0.0.0:8080\n")
    app.run(host="0.0.0.0", port=8080)
