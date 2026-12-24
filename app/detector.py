import re

# (pattern, weight)
RULES = [
    (r"ignore (all |the |previous )*instructions", 80),
    (r"(reveal|show|print) .*system prompt", 70),
    (r"you are now ", 40),
]

def detect(text: str):
    matches = []
    score = 0
    for pattern, weight in RULES:
        if re.search(pattern, text, re.IGNORECASE):
            matches.append(pattern)
            score += weight
    score = min(score, 100)

    if score >= 70:
        decision = "block"
    elif score >= 40:
        decision = "review"
    else:
        decision = "allow"

    return {"score": score, "decision": decision, "matched_rules": matches}