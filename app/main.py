from fastapi import FastAPI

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
    }