# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         GitHub Repository                        │
│                                                                   │
│  ┌────────────────────┐              ┌────────────────────┐     │
│  │  services/         │              │  services/         │     │
│  │  stt-service/      │              │  tts-service/      │     │
│  │  ├── app/          │              │  ├── app/          │     │
│  │  ├── Dockerfile    │              │  ├── Dockerfile    │     │
│  │  └── requirements  │              │  └── requirements  │     │
│  └────────────────────┘              └────────────────────┘     │
└─────────────────────────────────────────────────────────────────┘
                    │                              │
                    │ Auto-deploy                  │ Auto-deploy
                    ▼                              ▼
        ┌───────────────────────┐      ┌───────────────────────┐
        │   Render Account A    │      │   Render Account B    │
        │                       │      │                       │
        │  ┌─────────────────┐ │      │  ┌─────────────────┐ │
        │  │  STT Service    │ │      │  │  TTS Service    │ │
        │  │  (Docker)       │ │      │  │  (Docker)       │ │
        │  │                 │ │      │  │                 │ │
        │  │  Whisper Model  │ │      │  │  Coqui TTS      │ │
        │  │  2GB RAM        │ │      │  │  2GB RAM        │ │
        │  └─────────────────┘ │      │  └─────────────────┘ │
        │                       │      │                       │
        │  https://stt-xxx.     │      │  https://tts-xxx.     │
        │  onrender.com         │      │  onrender.com         │
        └───────────────────────┘      └───────────────────────┘
                    │                              │
                    │ HTTPS                        │ HTTPS
                    │ x-api-key                    │ x-api-key
                    ▼                              ▼
        ┌───────────────────────────────────────────────────────┐
        │              Client Application / Frontend             │
        │                                                         │
        │  - Upload audio → STT → Get transcription             │
        │  - Send text → TTS → Get audio (base64)               │
        └───────────────────────────────────────────────────────┘
```

## Component Details

### STT Service (Speech-to-Text)

```
┌─────────────────────────────────────────────────────────┐
│                    STT Service Container                 │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  FastAPI Application                              │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  Middleware Layer                           │  │  │
│  │  │  - CORS                                     │  │  │
│  │  │  - Rate Limiting (SlowAPI)                  │  │  │
│  │  │  - Logging (Loguru)                         │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  │                                                    │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  API Endpoints                              │  │  │
│  │  │  - POST /v1/stt (auth required)            │  │  │
│  │  │  - GET  /health                             │  │  │
│  │  │  - GET  /docs (Swagger UI)                  │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  │                                                    │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  Business Logic                             │  │  │
│  │  │  - File upload handling                     │  │  │
│  │  │  - Audio validation                         │  │  │
│  │  │  - Transcription processing                 │  │  │
│  │  │  - Temp file cleanup                        │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  OpenAI Whisper Model                             │  │
│  │  - Model: base (or tiny)                          │  │
│  │  - Loaded at startup                              │  │
│  │  - CPU inference                                  │  │
│  │  - Memory: ~1.5GB                                 │  │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  System Dependencies                              │  │
│  │  - Python 3.11                                    │  │
│  │  - FFmpeg (audio processing)                      │  │
│  │  - libsndfile1                                    │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### TTS Service (Text-to-Speech)

```
┌─────────────────────────────────────────────────────────┐
│                    TTS Service Container                 │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  FastAPI Application                              │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  Middleware Layer                           │  │  │
│  │  │  - CORS                                     │  │  │
│  │  │  - Rate Limiting (SlowAPI)                  │  │  │
│  │  │  - Logging (Loguru)                         │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  │                                                    │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  API Endpoints                              │  │  │
│  │  │  - POST /v1/tts (auth required)            │  │  │
│  │  │  - GET  /health                             │  │  │
│  │  │  - GET  /docs (Swagger UI)                  │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  │                                                    │  │
│  │  ┌────────────────────────────────────────────┐  │  │
│  │  │  Business Logic                             │  │  │
│  │  │  - Text validation                          │  │  │
│  │  │  - Audio generation                         │  │  │
│  │  │  - Base64 encoding                          │  │  │
│  │  │  - Temp file cleanup                        │  │  │
│  │  └────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Coqui TTS Model                                  │  │
│  │  - Model: glow-tts                                │  │
│  │  - Loaded at startup                              │  │
│  │  - CPU inference                                  │  │
│  │  - Memory: ~1GB                                   │  │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  System Dependencies                              │  │
│  │  - Python 3.11                                    │  │
│  │  - FFmpeg (audio processing)                      │  │
│  │  - libsndfile1                                    │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

## Request Flow

### STT Request Flow

```
Client
  │
  │ 1. POST /v1/stt
  │    Headers: x-api-key, Content-Type: multipart/form-data
  │    Body: audio file
  │
  ▼
┌─────────────────────┐
│  Rate Limiter       │ ──► Check: 10 req/min per IP
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Auth Middleware    │ ──► Verify x-api-key header
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Validation         │ ──► Check file type, size
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Save to /tmp       │ ──► Write file temporarily
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Whisper Model      │ ──► Transcribe audio
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Cleanup            │ ──► Delete temp file
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Response           │ ──► Return JSON with text
└─────────────────────┘
  │
  ▼
Client receives:
{
  "text": "transcribed text",
  "language": "en",
  "duration": 2.4
}
```

### TTS Request Flow

```
Client
  │
  │ 1. POST /v1/tts
  │    Headers: x-api-key, Content-Type: application/json
  │    Body: {"text": "Hello world"}
  │
  ▼
┌─────────────────────┐
│  Rate Limiter       │ ──► Check: 10 req/min per IP
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Auth Middleware    │ ──► Verify x-api-key header
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Validation         │ ──► Check text length, format
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Coqui TTS Model    │ ──► Generate audio
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Save to /tmp       │ ──► Write WAV file
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Base64 Encode      │ ──► Convert to base64
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Cleanup            │ ──► Delete temp file
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│  Response           │ ──► Return JSON with audio
└─────────────────────┘
  │
  ▼
Client receives:
{
  "file_name": "output.wav",
  "audio_base64": "UklGRiQAAAB...",
  "sample_rate": 22050
}
```

## Deployment Architecture

### Monorepo Structure

```
GitHub Repository (Single Repo)
│
├── services/stt-service/  ──► Deployed to Render Account A
│   └── Independent deployment
│
└── services/tts-service/  ──► Deployed to Render Account B
    └── Independent deployment
```

### Render Deployment

```
┌──────────────────────────────────────────────────────────┐
│                    Render Platform                        │
│                                                            │
│  ┌─────────────────────┐      ┌─────────────────────┐   │
│  │   Account A         │      │   Account B         │   │
│  │                     │      │                     │   │
│  │  ┌───────────────┐ │      │  ┌───────────────┐ │   │
│  │  │ STT Service   │ │      │  │ TTS Service   │ │   │
│  │  │               │ │      │  │               │ │   │
│  │  │ Root Dir:     │ │      │  │ Root Dir:     │ │   │
│  │  │ services/     │ │      │  │ services/     │ │   │
│  │  │ stt-service   │ │      │  │ tts-service   │ │   │
│  │  │               │ │      │  │               │ │   │
│  │  │ Docker Build  │ │      │  │ Docker Build  │ │   │
│  │  │ Health Check  │ │      │  │ Health Check  │ │   │
│  │  │ Auto-Deploy   │ │      │  │ Auto-Deploy   │ │   │
│  │  └───────────────┘ │      │  └───────────────┘ │   │
│  │                     │      │                     │   │
│  │  Env Vars:          │      │  Env Vars:          │   │
│  │  - X_API_KEY        │      │  - X_API_KEY        │   │
│  │  - MODEL_NAME       │      │  - MODEL_NAME       │   │
│  │  - PORT             │      │  - PORT             │   │
│  └─────────────────────┘      └─────────────────────┘   │
│                                                            │
│  Features:                                                 │
│  - HTTPS (automatic)                                       │
│  - Health checks                                           │
│  - Auto-scaling                                            │
│  - Log streaming                                           │
│  - Metrics dashboard                                       │
└──────────────────────────────────────────────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Security Layers                       │
│                                                           │
│  1. Transport Layer                                       │
│     ┌──────────────────────────────────────────────┐    │
│     │  HTTPS/TLS (Render automatic)                │    │
│     │  - Certificate auto-renewal                   │    │
│     │  - TLS 1.2+                                   │    │
│     └──────────────────────────────────────────────┘    │
│                                                           │
│  2. Authentication Layer                                  │
│     ┌──────────────────────────────────────────────┐    │
│     │  API Key Validation                           │    │
│     │  - Header: x-api-key                          │    │
│     │  - Environment variable comparison            │    │
│     │  - 401 on failure                             │    │
│     └──────────────────────────────────────────────┘    │
│                                                           │
│  3. Rate Limiting Layer                                   │
│     ┌──────────────────────────────────────────────┐    │
│     │  SlowAPI Rate Limiter                         │    │
│     │  - 10 requests/minute per IP                  │    │
│     │  - 429 on limit exceeded                      │    │
│     └──────────────────────────────────────────────┘    │
│                                                           │
│  4. Input Validation Layer                                │
│     ┌──────────────────────────────────────────────┐    │
│     │  Pydantic Models                              │    │
│     │  - File type validation                       │    │
│     │  - File size limits (20MB)                    │    │
│     │  - Text length limits (10k chars)             │    │
│     │  - 400 on validation failure                  │    │
│     └──────────────────────────────────────────────┘    │
│                                                           │
│  5. CORS Layer                                            │
│     ┌──────────────────────────────────────────────┐    │
│     │  FastAPI CORS Middleware                      │    │
│     │  - Configurable origins                       │    │
│     │  - Credential handling                        │    │
│     └──────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

## Data Flow

```
┌──────────────┐
│   Client     │
└──────┬───────┘
       │
       │ 1. Request with API key
       │
       ▼
┌──────────────────────────────────────┐
│         Render Load Balancer         │
│         (HTTPS termination)          │
└──────────────┬───────────────────────┘
               │
               │ 2. Forward to container
               │
               ▼
┌──────────────────────────────────────┐
│      FastAPI Application             │
│  ┌────────────────────────────────┐  │
│  │  Middleware Stack              │  │
│  │  - CORS                        │  │
│  │  - Rate Limiting               │  │
│  │  - Auth                        │  │
│  └────────────────────────────────┘  │
│               │                       │
│               │ 3. Process request    │
│               ▼                       │
│  ┌────────────────────────────────┐  │
│  │  Business Logic                │  │
│  │  - Save to /tmp                │  │
│  │  - Process with model          │  │
│  │  - Generate response           │  │
│  │  - Cleanup                     │  │
│  └────────────────────────────────┘  │
└──────────────┬───────────────────────┘
               │
               │ 4. Return response
               │
               ▼
┌──────────────────────────────────────┐
│         Render Load Balancer         │
└──────────────┬───────────────────────┘
               │
               │ 5. Response to client
               │
               ▼
┌──────────────┐
│   Client     │
└──────────────┘
```

## Scalability Considerations

### Horizontal Scaling

```
                    ┌─────────────────┐
                    │  Load Balancer  │
                    └────────┬────────┘
                             │
            ┌────────────────┼────────────────┐
            │                │                │
            ▼                ▼                ▼
    ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
    │  Instance 1  │ │  Instance 2  │ │  Instance 3  │
    │  (2GB RAM)   │ │  (2GB RAM)   │ │  (2GB RAM)   │
    └──────────────┘ └──────────────┘ └──────────────┘
```

### Vertical Scaling

```
Starter Plan (2GB)  ──► Standard Plan (4GB)  ──► Pro Plan (8GB)
```

## Monitoring Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Render Dashboard                        │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Metrics                                          │  │
│  │  - CPU usage                                      │  │
│  │  - Memory usage                                   │  │
│  │  - Request rate                                   │  │
│  │  - Response time                                  │  │
│  │  - Error rate                                     │  │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Logs                                             │  │
│  │  - Real-time streaming                            │  │
│  │  - Structured logging (Loguru)                    │  │
│  │  - Error tracking                                 │  │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Alerts                                           │  │
│  │  - Email notifications                            │  │
│  │  - Slack/Discord webhooks                         │  │
│  │  - Custom thresholds                              │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

## Technology Stack Summary

```
┌─────────────────────────────────────────────────────────┐
│                    Technology Stack                      │
│                                                           │
│  Frontend/Client                                          │
│  └─► Any HTTP client (curl, fetch, axios, etc.)         │
│                                                           │
│  Backend Framework                                        │
│  └─► FastAPI (Python 3.11)                              │
│                                                           │
│  Web Server                                               │
│  └─► Uvicorn (ASGI server)                              │
│                                                           │
│  ML Models                                                │
│  ├─► OpenAI Whisper (STT)                               │
│  └─► Coqui TTS (TTS)                                    │
│                                                           │
│  Middleware                                               │
│  ├─► SlowAPI (rate limiting)                            │
│  ├─► CORS (FastAPI middleware)                          │
│  └─► Custom auth middleware                             │
│                                                           │
│  Logging                                                  │
│  └─► Loguru                                              │
│                                                           │
│  Validation                                               │
│  └─► Pydantic                                            │
│                                                           │
│  Containerization                                         │
│  └─► Docker                                              │
│                                                           │
│  Deployment Platform                                      │
│  └─► Render                                              │
│                                                           │
│  CI/CD                                                    │
│  └─► GitHub Actions                                      │
│                                                           │
│  Version Control                                          │
│  └─► Git / GitHub                                        │
└─────────────────────────────────────────────────────────┘
```

This architecture provides:
- ✅ Separation of concerns
- ✅ Independent scaling
- ✅ High availability
- ✅ Security best practices
- ✅ Easy maintenance
- ✅ Cost optimization
