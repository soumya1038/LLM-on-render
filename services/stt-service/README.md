# STT Service (Speech-to-Text)

FastAPI microservice for converting audio to text using OpenAI Whisper.

## Features

- **Model**: OpenAI Whisper (base/tiny/small)
- **Endpoints**: `/v1/stt` (POST), `/health` (GET)
- **Security**: API key authentication via `x-api-key` header
- **Rate Limiting**: 10 requests/minute per IP
- **Supported Formats**: WAV, MP3, M4A

## API Endpoints

### POST /v1/stt

Transcribe audio file to text.

**Request:**
```bash
curl -X POST "http://localhost:8080/v1/stt" \
  -H "x-api-key: your-secret-key" \
  -F "file=@audio.wav" \
  -F "language=en"
```

**Response:**
```json
{
  "text": "Hello world, this is a test",
  "language": "en",
  "duration": 2.4
}
```

**Parameters:**
- `file` (required): Audio file (multipart/form-data)
- `language` (optional): ISO language code (e.g., "en", "es")

**Status Codes:**
- `200`: Success
- `400`: Invalid request
- `401`: Invalid API key
- `415`: Unsupported media type
- `429`: Rate limit exceeded
- `500`: Server error
- `503`: Model not ready

### GET /health

Check service health and model readiness.

**Response:**
```json
{
  "status": "ok",
  "model": "base",
  "ready": true
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `X_API_KEY` | API key for authentication | None (optional) |
| `MODEL_NAME` | Whisper model (tiny/base/small) | `base` |
| `PORT` | Server port | `8080` |

## Local Development

### Using Docker

```bash
# Build
docker build -t stt-service .

# Run
docker run -p 8080:8080 \
  -e X_API_KEY=your-secret-key \
  -e MODEL_NAME=base \
  stt-service
```

### Using Python

```bash
# Install dependencies
pip install -r requirements.txt

# Run
X_API_KEY=your-secret-key MODEL_NAME=base uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Render Deployment

1. **Create Web Service** on Render
2. **Connect GitHub repo**
3. **Configure:**
   - **Root Directory**: `services/stt-service`
   - **Environment**: Docker
   - **Plan**: Starter (2GB RAM minimum)
4. **Environment Variables:**
   - `X_API_KEY`: Your secure API key
   - `MODEL_NAME`: `base` (or `tiny` for lower memory)
   - `PORT`: `8080`
5. **Deploy**

### Resource Requirements

- **Whisper-tiny**: ~1GB RAM
- **Whisper-base**: ~2GB RAM (recommended)
- **Whisper-small**: ~3GB RAM

## Testing

```bash
# Health check
curl http://localhost:8080/health

# Transcribe audio
curl -X POST "http://localhost:8080/v1/stt" \
  -H "x-api-key: your-secret-key" \
  -F "file=@test.wav"
```

## Troubleshooting

- **Model fails to load**: Reduce model size (use `tiny` instead of `base`)
- **Out of memory**: Increase Render plan or use smaller model
- **Slow transcription**: Expected on CPU; consider shorter audio files
- **Rate limit errors**: Adjust `slowapi` limits in `api.py`

## Security Notes

- Always set `X_API_KEY` in production
- Use HTTPS (provided by Render)
- File size limit: 20MB (configurable)
- Temporary files auto-deleted after processing
