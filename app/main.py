from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.routes import router

app = FastAPI(title="PromptShield")
app.include_router(router)

@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/docs")