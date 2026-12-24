from flask import Blueprint, jsonify, request
from detection.rules import analyze

api = Blueprint("api", __name__)

def error(code, message, status=400):
    return jsonify(error={"code": code, "message": message}), status

@api.post("/api/analyze")
def analyze_prompt():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("prompt", ""), str):
        return error("INVALID_JSON", "Send JSON with a text 'prompt'.")
    prompt = data.get("prompt", "")
    if not prompt.strip():
        return error("EMPTY_PROMPT", "Prompt must not be empty.")
    if len(prompt) > 4000:
        return error("PROMPT_TOO_LONG", "Prompt exceeds 4,000 characters.", 413)
    return jsonify(analyze(prompt))