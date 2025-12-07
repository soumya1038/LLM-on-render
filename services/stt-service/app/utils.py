from fastapi import HTTPException
import os
from loguru import logger

def verify_api_key(api_key: str):
    expected_key = os.getenv("X_API_KEY")
    if not expected_key:
        logger.warning("X_API_KEY not set in environment")
        return
    if api_key != expected_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

def cleanup_file(path: str):
    try:
        if os.path.exists(path):
            os.remove(path)
            logger.info(f"Cleaned up file: {path}")
    except Exception as e:
        logger.error(f"Failed to cleanup file {path}: {e}")
