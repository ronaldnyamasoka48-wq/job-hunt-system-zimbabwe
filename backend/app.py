import sys
import os
import json
import re

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

from modules.parser import parse_job_text, save_entries
from modules.leads import generate_leads
from modules.outreach import generate_outreach

app = Flask(__name__)
CORS(app)

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG_PATH = os.path.join(BASE, "config.json")
JOBS_PATH = os.path.join(BASE, "data", "jobs.json")


def load_config():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)


def save_config(config):
    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=2)


def get_active_categories(config):
    return {k: v for k, v in config["categories"].items() if v.get("active", True)}


def classify_outreach_category(company, role, config):
    active = get_active_categories(config)
    category = "tech"
    ngo_keywords = ["foundation", "world vision", "plan international", "oxfam", "snv", "practical action", "care", "unicef", "undp", "ngo"]
    company_lower = company.lower()
    for kw in ngo_keywords:
        if kw in company_lower:
            category = "ngo"
            break
    for cat_key, cat_val in active.items():
        if category == "ngo" and cat_key != "healthcare":
            continue
        for r in cat_val.get("roles", []):
            if r.lower() in role.lower() or role.lower() in r.lower():
                category = cat_key
                break
    return category


@app.route("/api/status", methods=["GET"])
def api_status():
    config = load_config()
    active_count = sum(1 for c in config["categories"].values() if c.get("active", True))
    jobs = []
    try:
        with open(JOBS_PATH, "r") as f:
            jobs = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return jsonify({
        "skills": config["user"]["skills"],
        "target_markets": config["user"]["target_markets"],
        "categories": config["categories"],
        "active_count": active_count,
        "total_categories": len(config["categories"]),
        "job_count": len(jobs),
    })


@app.route("/api/jobs", methods=["GET"])
def api_get_jobs():
    try:
        with open(JOBS_PATH, "r") as f:
            jobs = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        jobs = []
    return jsonify(jobs)


@app.route("/api/parse", methods=["POST"])
def api_parse():
    data = request.get_json()
    text = data.get("text", "")
    if not text:
        return jsonify({"error": "No text provided"}), 400
    config = load_config()
    active = get_active_categories(config)
    entries = parse_job_text(text, active)
    n = save_entries(entries, JOBS_PATH)
    return jsonify({"parsed": n, "entries": entries})


@app.route("/api/leads", methods=["POST"])
def api_leads():
    data = request.get_json()
    industry = data.get("industry", "")
    config = load_config()
    results = generate_leads(industry, config)
    return jsonify(results)


@app.route("/api/outreach", methods=["POST"])
def api_outreach():
    data = request.get_json()
    company = data.get("company", "")
    role = data.get("role", "")
    if not company or not role:
        return jsonify({"error": "Company and role required"}), 400
    config = load_config()
    category = classify_outreach_category(company, role, config)
    outreach = generate_outreach(company, role, category)
    return jsonify(outreach)


@app.route("/api/filter", methods=["POST"])
def api_filter():
    data = request.get_json()
    action = data.get("action")
    category = data.get("category", "")
    if action not in ("on", "off") or not category:
        return jsonify({"error": "Invalid filter command"}), 400
    config = load_config()
    if category not in config["categories"]:
        return jsonify({"error": f"Category '{category}' not found"}), 404
    config["categories"][category]["active"] = (action == "on")
    save_config(config)
    return jsonify({"category": category, "active": action == "on"})


FRONTEND_DIST = os.path.join(BASE, "frontend", "dist")


@app.route("/")
def serve_index():
    return send_from_directory(FRONTEND_DIST, "index.html")


@app.route("/assets/<path:filename>")
def serve_assets(filename):
    return send_from_directory(os.path.join(FRONTEND_DIST, "assets"), filename)


@app.route("/vite.svg")
def serve_favicon():
    return send_from_directory(FRONTEND_DIST, "vite.svg")


if __name__ == "__main__":
    print("Starting Job Hunt System on http://localhost:5000")
    app.run(debug=True, port=5000)
