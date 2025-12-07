# Quick Start Guide

Get both services running locally in under 5 minutes.

## Prerequisites

- Docker & Docker Compose installed
- Git installed

## 1. Clone & Start

```bash
# Clone repository
git clone <your-repo-url>
cd <repo-name>

# Start both services
docker-compose up --build
```

Wait 2-3 minutes for models to download on first run.

## 2. Verify Services

```bash
# Check STT service (port 8081)
curl http://localhost:8081/health

# Check TTS service (port 8082)
curl http://localhost:8082/health
```

Expected response:
```json
{
  "status": "ok",
  "model": "base",
  "ready": true
}
```

## 3. Test STT (Speech-to-Text)

Create a test audio file or use existing one:

```bash
curl -X POST "http://localhost:8081/v1/stt" \
  -H "x-api-key: dev-secret-key" \
  -F "file=@your-audio.wav"
```

Response:
```json
{
  "text": "transcribed text here",
  "language": "en",
  "duration": 2.4
}
```

## 4. Test TTS (Text-to-Speech)

```bash
curl -X POST "http://localhost:8082/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: dev-secret-key" \
  -d '{"text": "Hello world, this is a test"}' \
  | jq -r '.audio_base64' | base64 -d > output.wav
```

Play the generated `output.wav` file.

## 5. Interactive API Docs

Open in browser:
- STT: http://localhost:8081/docs
- TTS: http://localhost:8082/docs

## Common Commands

```bash
# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Rebuild after code changes
docker-compose up --build

# Run specific service
docker-compose up stt
docker-compose up tts
```

## Environment Variables

Edit `docker-compose.yml` to change:

```yaml
environment:
  - X_API_KEY=your-secret-key    # Change API key
  - MODEL_NAME=tiny              # Use smaller model
  - PORT=8080                    # Change port
```

## Troubleshooting

### Services won't start
- Check Docker is running: `docker ps`
- Check ports 8081/8082 are free: `netstat -an | grep 808`
- View logs: `docker-compose logs`

### Out of memory
- Close other applications
- Use smaller models:
  - STT: `MODEL_NAME=tiny`
  - TTS: Use default (already lightweight)

### Slow performance
- First request is slower (model loading)
- CPU-only inference takes time (expected)
- Keep audio/text short for faster results

## Next Steps

1. ✅ Services running locally
2. 📖 Read [DEPLOYMENT.md](DEPLOYMENT.md) for Render deployment
3. 📖 Check service READMEs for detailed API docs
4. 🚀 Deploy to production

## API Quick Reference

### STT Endpoint

```bash
POST /v1/stt
Headers: x-api-key: <key>
Body: multipart/form-data with "file" field
```

### TTS Endpoint

```bash
POST /v1/tts
Headers: 
  Content-Type: application/json
  x-api-key: <key>
Body: {"text": "your text here"}
```

### Health Check

```bash
GET /health
No authentication required
```

## Support

- Issues: Open GitHub issue
- Docs: See README.md and service-specific READMEs
- Examples: Check `test_api.sh` scripts in each service folder
