from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.config.settings import settings

app = FastAPI(
    title="AI Multi-Model Chat",
    description="Multi-provider LLM chat service",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "ai-multimodel-chat",
        "openai_configured": bool(settings.openai_api_key),
        "gemini_configured": bool(settings.gemini_api_key),
    }

app.include_router(chat_router)