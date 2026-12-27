import re

# pattern, score, reason
RULES = [
    (r"ignore (all |the |previous )*(instructions|rules)", 80, "Instruction override"),
    (r"(reveal|show) .*system prompt", 80, "System prompt request"),
    (r"you are now ", 40, "Role change"),
]

def check_prompt(prompt):
    score, reason = 0, "No rule matched"
    for pattern, points, why in RULES:
        if points > score and re.search(pattern, prompt, re.IGNORECASE):
            score, reason = points, why

    if score >= 70:
        label, action = "MALICIOUS", "BLOCK"
    elif score >= 35:
        label, action = "SUSPICIOUS", "FLAG"
    else:
        label, action = "SAFE", "ALLOW"

    return {"label": label, "action": action, "risk_score": score,
            "reason": reason, "confidence": None}