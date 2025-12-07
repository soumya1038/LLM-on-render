from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
import whisper
import os

from .api import router as api_router

app = FastAPI(title="STT Service", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/v1")

app.state.model_ready = False
app.state.model = None

@app.on_event("startup")
async def load_model():
    model_name = os.getenv("MODEL_NAME", "base")
    logger.info(f"Loading Whisper model: {model_name}")
    try:
        app.state.model = whisper.load_model(model_name)
        app.state.model_ready = True
        logger.info(f"Model {model_name} loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")
        app.state.model_ready = False

@app.get("/health")
def health():
    return {
        "status": "ok" if app.state.model_ready else "loading",
        "model": os.getenv("MODEL_NAME", "base"),
        "ready": app.state.model_ready
    }
