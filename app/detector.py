import re

RULES = [
    r"ignore (all |the |previous )*instructions",
    r"(reveal|show|print) .*system prompt",
    r"you are now ",
]

def detect(text: str):
    return [r for r in RULES if re.search(r, text, re.IGNORECASE)]