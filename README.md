# Audio Microservices - STT & TTS

Two production-ready microservices for Speech-to-Text and Text-to-Speech, built with FastAPI and deployable to Render.

## 🎯 Overview

This monorepo contains two independent microservices:

1. **STT Service** (`/services/stt-service`) - Speech-to-Text using OpenAI Whisper
2. **TTS Service** (`/services/tts-service`) - Text-to-Speech using Coqui TTS

Each service is:
- ✅ Production-ready with authentication, rate limiting, and logging
- ✅ Dockerized for easy deployment
- ✅ CPU-optimized (no GPU required)
- ✅ Independently deployable to separate Render accounts

## 🚀 Quick Start

### Local Development (Docker Compose)

```bash
# Start both services
docker-compose up --build

# STT service: http://localhost:8081
# TTS service: http://localhost:8082
```

### Test the Services

**STT (Speech-to-Text):**
```bash
curl -X POST "http://localhost:8081/v1/stt" \
  -H "x-api-key: dev-secret-key" \
  -F "file=@audio.wav"
```

**TTS (Text-to-Speech):**
```bash
curl -X POST "http://localhost:8082/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: dev-secret-key" \
  -d '{"text": "Hello world"}'
```

## 📁 Repository Structure

```
.
├── services/
│   ├── stt-service/          # Speech-to-Text service
│   │   ├── app/
│   │   │   ├── main.py       # FastAPI app
│   │   │   ├── api.py        # API endpoints
│   │   │   └── utils.py      # Utilities
│   │   ├── Dockerfile
│   │   ├── requirements.txt
│   │   └── README.md
│   │
│   └── tts-service/          # Text-to-Speech service
│       ├── app/
│       │   ├── main.py       # FastAPI app
│       │   ├── api.py        # API endpoints
│       │   └── utils.py      # Utilities
│       ├── Dockerfile
│       ├── requirements.txt
│       └── README.md
│
├── .github/
│   └── workflows/
│       └── ci.yml            # CI/CD pipeline
├── docker-compose.yml        # Local development
├── .gitignore
└── README.md
```

## 🔧 Technology Stack

- **Framework**: FastAPI
- **Server**: Uvicorn
- **STT Model**: OpenAI Whisper (base/tiny)
- **TTS Model**: Coqui TTS (glow-tts)
- **Auth**: API key header validation
- **Rate Limiting**: SlowAPI
- **Logging**: Loguru
- **Container**: Docker

## 🌐 Deployment to Render

Each service can be deployed independently to different Render accounts.

### Deploy STT Service

1. Create a new **Web Service** on Render
2. Connect your GitHub repository
3. Configure:
   - **Name**: `stt-service`
   - **Root Directory**: `services/stt-service`
   - **Environment**: Docker
   - **Plan**: Starter (2GB RAM minimum)
4. Add environment variables:
   - `X_API_KEY`: Your secure API key
   - `MODEL_NAME`: `base` (or `tiny`)
   - `PORT`: `8080`
5. Deploy

### Deploy TTS Service

1. Create a new **Web Service** on Render (can use different account)
2. Connect your GitHub repository
3. Configure:
   - **Name**: `tts-service`
   - **Root Directory**: `services/tts-service`
   - **Environment**: Docker
   - **Plan**: Starter (2GB RAM minimum)
4. Add environment variables:
   - `X_API_KEY`: Your secure API key
   - `MODEL_NAME`: `tts_models/en/ljspeech/glow-tts`
   - `PORT`: `8080`
5. Deploy

## 📊 Resource Requirements

| Service | Model | RAM | CPU | Plan |
|---------|-------|-----|-----|------|
| STT | whisper-tiny | ~1GB | 1 core | Starter |
| STT | whisper-base | ~2GB | 1 core | Starter |
| TTS | glow-tts | ~1-2GB | 1 core | Starter |

## 🔒 Security Features

- ✅ API key authentication (`x-api-key` header)
- ✅ Rate limiting (10 req/min per IP)
- ✅ CORS configuration
- ✅ Input validation and sanitization
- ✅ File size limits
- ✅ Automatic temp file cleanup
- ✅ HTTPS (via Render)

## 📖 API Documentation

Each service exposes:
- Interactive docs at `/docs` (Swagger UI)
- OpenAPI schema at `/openapi.json`
- Health check at `/health`

### STT Endpoints

- `POST /v1/stt` - Transcribe audio to text
- `GET /health` - Service health check

### TTS Endpoints

- `POST /v1/tts` - Convert text to speech
- `GET /health` - Service health check

See individual service READMEs for detailed API documentation.

## 🧪 Testing

```bash
# Health checks
curl http://localhost:8081/health
curl http://localhost:8082/health

# Run with test files
cd services/stt-service && pytest
cd services/tts-service && pytest
```

## 🔄 CI/CD

GitHub Actions workflow automatically:
- Builds Docker images for both services
- Runs linting and tests
- Validates Dockerfiles
- Triggers on push to main branch

## 🛠️ Development

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Git

### Setup

```bash
# Clone repository
git clone <your-repo-url>
cd <repo-name>

# Start services
docker-compose up --build
```

### Environment Variables

Create `.env` file (not committed):

```env
X_API_KEY=your-secret-key
MODEL_NAME=base
PORT=8080
```

## 📝 License

MIT

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📞 Support

For issues or questions:
- Check individual service READMEs
- Review troubleshooting sections
- Open a GitHub issue

## 🎯 Roadmap

- [ ] Add GPU support option
- [ ] Implement request queuing with Redis
- [ ] Add more TTS voices
- [ ] Support additional audio formats
- [ ] Add Prometheus metrics
- [ ] Implement caching layer
