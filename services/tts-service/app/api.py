from fastapi import APIRouter, HTTPException, Header, Request
from pydantic import BaseModel, Field
from slowapi import Limiter
from slowapi.util import get_remote_address
from loguru import logger
import base64
import uuid
import os

from .utils import verify_api_key, cleanup_file

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

class TTSRequest(BaseModel):
    text: str = Field(..., max_length=10000)
    voice: str = Field(default="default")
    format: str = Field(default="wav")
    sample_rate: int = Field(default=22050)

@router.post("/tts")
@limiter.limit("10/minute")
async def text_to_speech(
    request: Request,
    tts_request: TTSRequest,
    x_api_key: str = Header(None)
):
    verify_api_key(x_api_key)
    
    if not request.app.state.model_ready:
        raise HTTPException(status_code=503, detail="Model not ready")
    
    if not tts_request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    output_path = f"/tmp/{uuid.uuid4()}.wav"
    
    try:
        logger.info(f"Generating speech for text: {tts_request.text[:50]}...")
        
        # Generate audio
        request.app.state.model.tts_to_file(
            text=tts_request.text,
            file_path=output_path
        )
        
        # Read and encode as base64
        with open(output_path, "rb") as f:
            audio_data = f.read()
            audio_base64 = base64.b64encode(audio_data).decode("utf-8")
        
        return {
            "file_name": f"output.{tts_request.format}",
            "audio_base64": audio_base64,
            "sample_rate": tts_request.sample_rate
        }
    
    except Exception as e:
        logger.error(f"TTS generation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        cleanup_file(output_path)
