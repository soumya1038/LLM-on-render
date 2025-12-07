from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from TTS.api import TTS
import os

from .api import router as api_router

app = FastAPI(title="TTS Service", version="1.0.0")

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
    model_name = os.getenv("MODEL_NAME", "tts_models/en/ljspeech/glow-tts")
    logger.info(f"Loading TTS model: {model_name}")
    try:
        app.state.model = TTS(model_name=model_name, progress_bar=False, gpu=False)
        app.state.model_ready = True
        logger.info(f"Model {model_name} loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")
        app.state.model_ready = False

@app.get("/health")
def health():
    return {
        "status": "ok" if app.state.model_ready else "loading",
        "model": os.getenv("MODEL_NAME", "glow-tts"),
        "ready": app.state.model_ready
    }
