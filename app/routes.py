from fastapi import APIRouter
from app.detector import detect
from app.schemas import Prompt

router = APIRouter()

@router.post("/check")
def check(prompt: Prompt):
    matches = detect(prompt.text)
    return {"safe": not matches, "matched_rules": matches}