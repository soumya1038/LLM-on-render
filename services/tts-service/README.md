# TTS Service (Text-to-Speech)

FastAPI microservice for converting text to speech using Coqui TTS.

## Features

- **Model**: Coqui TTS (glow-tts/tacotron2)
- **Endpoints**: `/v1/tts` (POST), `/health` (GET)
- **Security**: API key authentication via `x-api-key` header
- **Rate Limiting**: 10 requests/minute per IP
- **Output**: Base64-encoded WAV audio

## API Endpoints

### POST /v1/tts

Convert text to speech audio.

**Request:**
```bash
curl -X POST "http://localhost:8080/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-secret-key" \
  -d '{
    "text": "Hello world, this is a test",
    "voice": "default",
    "format": "wav",
    "sample_rate": 22050
  }'
```

**Response:**
```json
{
  "file_name": "output.wav",
  "audio_base64": "UklGRiQAAABXQVZFZm10...",
  "sample_rate": 22050
}
```

**Parameters:**
- `text` (required): Text to convert (max 10,000 characters)
- `voice` (optional): Voice selection (default: "default")
- `format` (optional): Output format (default: "wav")
- `sample_rate` (optional): Sample rate in Hz (default: 22050)

**Status Codes:**
- `200`: Success
- `400`: Invalid request (empty text, too long)
- `401`: Invalid API key
- `429`: Rate limit exceeded
- `500`: Server error
- `503`: Model not ready

### GET /health

Check service health and model readiness.

**Response:**
```json
{
  "status": "ok",
  "model": "glow-tts",
  "ready": true
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `X_API_KEY` | API key for authentication | None (optional) |
| `MODEL_NAME` | TTS model name | `tts_models/en/ljspeech/glow-tts` |
| `PORT` | Server port | `8080` |

## Local Development

### Using Docker

```bash
# Build
docker build -t tts-service .

# Run
docker run -p 8080:8080 \
  -e X_API_KEY=your-secret-key \
  -e MODEL_NAME=tts_models/en/ljspeech/glow-tts \
  tts-service
```

### Using Python

```bash
# Install dependencies
pip install -r requirements.txt

# Run
X_API_KEY=your-secret-key uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Render Deployment

1. **Create Web Service** on Render
2. **Connect GitHub repo**
3. **Configure:**
   - **Root Directory**: `services/tts-service`
   - **Environment**: Docker
   - **Plan**: Starter (2GB RAM minimum)
4. **Environment Variables:**
   - `X_API_KEY`: Your secure API key
   - `MODEL_NAME`: `tts_models/en/ljspeech/glow-tts`
   - `PORT`: `8080`
5. **Deploy**

### Resource Requirements

- **glow-tts**: ~1-2GB RAM
- **tacotron2**: ~2GB RAM

## Decoding Audio

To decode the base64 audio in Python:

```python
import base64

audio_bytes = base64.b64decode(response["audio_base64"])
with open("output.wav", "wb") as f:
    f.write(audio_bytes)
```

In JavaScript:

```javascript
const audioBlob = new Blob(
  [Uint8Array.from(atob(response.audio_base64), c => c.charCodeAt(0))],
  { type: 'audio/wav' }
);
const audioUrl = URL.createObjectURL(audioBlob);
```

## Testing

```bash
# Health check
curl http://localhost:8080/health

# Generate speech
curl -X POST "http://localhost:8080/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: your-secret-key" \
  -d '{"text": "Hello world"}' | jq -r '.audio_base64' | base64 -d > output.wav
```

## Troubleshooting

- **Model fails to load**: Check internet connection (first run downloads model)
- **Out of memory**: Increase Render plan or use lighter model
- **Slow generation**: Expected on CPU; keep text under 500 characters for faster response
- **Rate limit errors**: Adjust `slowapi` limits in `api.py`

## Security Notes

- Always set `X_API_KEY` in production
- Use HTTPS (provided by Render)
- Text length limited to 10,000 characters
- Temporary files auto-deleted after processing
