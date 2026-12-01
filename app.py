from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from backend.config import Config
from backend.db import Repository
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)
repo = Repository(Config.MONGODB_URI, Config.MONGODB_DATABASE)


def required(data, fields):
    missing = [field for field in fields if not str(data.get(field, "")).strip()]
    if missing:
        return f"Missing required fields: {', '.join(missing)}"
    return None


@app.get("/api/health")
def health():
    return jsonify({"ok": True, "service": "green-bengaluru-api", "database": "mongodb" if repo.using_mongodb else "demo-memory"})


@app.get("/api/reports")
def list_reports():
    return jsonify(repo.find("reports"))


@app.post("/api/reports")
def create_report():
    data = request.get_json(silent=True) or {}
    error = required(data, ["category", "description", "location"])
    if error:
        return jsonify({"error": error}), 400
    document = {"category": data["category"].strip(), "description": data["description"].strip(), "location": data["location"].strip(), "image_url": data.get("image_url", "").strip(), "status": "pending"}
    return jsonify(repo.insert("reports", document)), 201


@app.get("/api/volunteers")
def list_volunteers():
    return jsonify(repo.find("volunteers"))


@app.post("/api/volunteers")
def create_volunteer():
    data = request.get_json(silent=True) or {}
    error = required(data, ["name", "email", "interests", "availability"])
    if error:
        return jsonify({"error": error}), 400
    document = {"name": data["name"].strip(), "email": data["email"].strip(), "phone": data.get("phone", "").strip(), "interests": data["interests"].strip(), "availability": data["availability"].strip(), "status": "pending"}
    return jsonify(repo.insert("volunteers", document)), 201


@app.post("/api/actions/complete")
def complete_action():
    data = request.get_json(silent=True) or {}
    error = required(data, ["name", "action"])
    if error:
        return jsonify({"error": error}), 400
    try:
        points = max(1, min(int(data.get("points", 10)), 100))
    except (TypeError, ValueError):
        return jsonify({"error": "points must be a whole number"}), 400
    return jsonify(repo.insert("actions", {"name": data["name"].strip(), "action": data["action"].strip(), "points": points})), 201


@app.get("/api/leaderboard")
def leaderboard():
    totals = {}
    for action in repo.find("actions", limit=1000):
        name = action.get("name", "Anonymous")
        totals[name] = totals.get(name, 0) + int(action.get("points", 0))
    result = [{"name": name, "points": points} for name, points in totals.items()]
    result.sort(key=lambda item: item["points"], reverse=True)
    return jsonify(result[:20])


@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip().lower()
    if not message:
        return jsonify({"error": "Message is required"}), 400
    if any(word in message for word in ["waste", "garbage", "plastic"]):
        answer = "Start by separating wet and dry waste, avoiding single-use plastic, and reporting repeated dumping through the Pollution Report form."
    elif any(word in message for word in ["tree", "plant", "greenery"]):
        answer = "Choose native trees, request permission before planting on public land, and join a verified local planting drive."
    elif any(word in message for word in ["pollution", "air", "smoke"]):
        answer = "Record the location, time, category, and a clear description. You can submit it in the Pollution Report section for community review."
    else:
        answer = "I can help with pollution reporting, waste reduction, tree care, public transport, volunteering, and green points."
    return jsonify({"answer": answer, "provider": "starter-rules"})


def admin_key_valid():
    return request.headers.get("X-Admin-Key") == Config.ADMIN_API_KEY


@app.patch("/api/admin/reports/<item_id>")
def update_report(item_id):
    if not admin_key_valid():
        return jsonify({"error": "Admin key required"}), 401
    status = (request.get_json(silent=True) or {}).get("status", "").strip()
    if status not in {"pending", "in_review", "resolved", "rejected"}:
        return jsonify({"error": "Invalid status"}), 400
    if not repo.update_status("reports", item_id, status):
        return jsonify({"error": "Report not found"}), 404
    return jsonify({"ok": True})


@app.patch("/api/admin/volunteers/<item_id>")
def update_volunteer(item_id):
    if not admin_key_valid():
        return jsonify({"error": "Admin key required"}), 401
    status = (request.get_json(silent=True) or {}).get("status", "").strip()
    if status not in {"pending", "approved", "rejected"}:
        return jsonify({"error": "Invalid status"}), 400
    if not repo.update_status("volunteers", item_id, status):
        return jsonify({"error": "Volunteer not found"}), 404
    return jsonify({"ok": True})


@app.get("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/manus-routes.json")
def route_manifest():
    return send_from_directory(os.path.join(BASE_DIR, "public"), "manus-routes.json")


@app.get("/<path:path>")
def frontend_files(path):
    return send_from_directory(FRONTEND_DIR, path)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=True)
