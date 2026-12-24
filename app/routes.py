from fastapi import APIRouter
from app.database import SessionLocal, Check
from app.detector import detect
from app.schemas import Prompt

router = APIRouter()

@router.post("/check")
def check(prompt: Prompt):
    result = detect(prompt.text)
    with SessionLocal() as db:
        db.add(Check(score=result["score"], decision=result["decision"]))
        db.commit()
    return result

@router.get("/history")
def history():
    with SessionLocal() as db:
        rows = db.query(Check).order_by(Check.id.desc()).limit(20).all()
        return [
            {"id": r.id, "score": r.score, "decision": r.decision, "time": r.created_at}
            for r in rows
        ]