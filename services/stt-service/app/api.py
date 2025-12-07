from fastapi import APIRouter, UploadFile, File, HTTPException, Header, Request, Depends
from slowapi import Limiter
from slowapi.util import get_remote_address
from loguru import logger
import os
import uuid
import aiofiles

from .utils import verify_api_key, cleanup_file

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/stt")
@limiter.limit("10/minute")
async def speech_to_text(
    request: Request,
    file: UploadFile = File(...),
    language: str = None,
    x_api_key: str = Header(None)
):
    verify_api_key(x_api_key)
    
    if not request.app.state.model_ready:
        raise HTTPException(status_code=503, detail="Model not ready")
    
    # Validate file type
    allowed_types = ["audio/wav", "audio/mpeg", "audio/mp4", "audio/x-m4a"]
    if file.content_type and file.content_type not in allowed_types:
        raise HTTPException(status_code=415, detail="Unsupported media type")
    
    # Save uploaded file
    file_ext = file.filename.split(".")[-1] if "." in file.filename else "wav"
    temp_path = f"/tmp/{uuid.uuid4()}.{file_ext}"
    
    try:
        async with aiofiles.open(temp_path, "wb") as f:
            content = await file.read()
            await f.write(content)
        
        logger.info(f"Processing audio file: {temp_path}")
        
        # Transcribe
        result = request.app.state.model.transcribe(
            temp_path,
            language=language,
            fp16=False
        )
        
        return {
            "text": result["text"].strip(),
            "language": result.get("language", language or "unknown"),
            "duration": result.get("duration", 0)
        }
    
    except Exception as e:
        logger.error(f"Transcription error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        cleanup_file(temp_path)
