import re

RULES = [
    (r"ignore (all |the |previous )*instructions", 80, "Instruction override detected"),
    (r"(reveal|show|print) .*system prompt", 80, "System prompt request detected"),
    (r"you are now ", 40, "Possible role change"),
]

def analyze(text):
    score, reason = 0, "No rule matched"
    for pattern, weight, why in RULES:
        if weight > score and re.search(pattern, text, re.IGNORECASE):
            score, reason = weight, why
    if score >= 70:
        label, action = "MALICIOUS", "BLOCK"
    elif score >= 35:
        label, action = "SUSPICIOUS", "FLAG"
    else:
        label, action = "SAFE", "ALLOW"
    return {"label": label, "risk_score": score, "confidence": None,
            "reason": reason, "action": action}