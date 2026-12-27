from flask import Flask, request
from detection.rules import check_prompt
app = Flask(__name__)

@app.get("/")
def home():
    return "PromptShield is running"

def error(code, message, status=400):
    return {"error": {"code": code, "message": message}}, status

@app.post("/api/analyze")
def analyze():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not isinstance(data.get("prompt", ""), str):
        return error("INVALID_JSON", "Send JSON with a text 'prompt'.")

    prompt = data.get("prompt", "")

    if not prompt.strip():
        return error("EMPTY_PROMPT", "Prompt must not be empty.")

    if len(prompt) > 4000:
        return error("PROMPT_TOO_LONG", "Prompt is over 4,000 characters.", 413)

    return check_prompt(prompt)

if __name__ == "__main__":
    app.run(port=5000)