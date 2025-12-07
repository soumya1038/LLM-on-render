# 🚀 Get Started in 3 Steps

## Step 1: Test Locally (5 minutes)

```bash
# Start both services
docker-compose up --build

# Wait for models to load (2-3 minutes on first run)
# You'll see: "Model loaded successfully" in logs
```

**Verify services are running:**

```bash
# Terminal 1: Check STT
curl http://localhost:8081/health

# Terminal 2: Check TTS
curl http://localhost:8082/health
```

Expected output:
```json
{"status": "ok", "model": "base", "ready": true}
```

## Step 2: Test the APIs (2 minutes)

### Test TTS (easier, no audio file needed):

```bash
curl -X POST "http://localhost:8082/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: dev-secret-key" \
  -d '{"text": "Hello world, this is a test"}' \
  | jq -r '.audio_base64' | base64 -d > test_output.wav
```

Play `test_output.wav` - you should hear the generated speech!

### Test STT (requires audio file):

If you have a WAV file:
```bash
curl -X POST "http://localhost:8081/v1/stt" \
  -H "x-api-key: dev-secret-key" \
  -F "file=@your-audio.wav"
```

Or use the TTS output:
```bash
curl -X POST "http://localhost:8081/v1/stt" \
  -H "x-api-key: dev-secret-key" \
  -F "file=@test_output.wav"
```

## Step 3: Deploy to Render (15 minutes)

### Prerequisites:
1. Push code to GitHub
2. Create Render account(s)

### Deploy STT Service:

1. Go to https://render.com/dashboard
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `stt-service`
   - **Root Directory**: `services/stt-service`
   - **Environment**: Docker
   - **Plan**: Starter
5. Add environment variables:
   ```
   X_API_KEY=<generate with: openssl rand -hex 32>
   MODEL_NAME=base
   PORT=8080
   ```
6. Click **"Create Web Service"**
7. Wait 5-10 minutes for deployment

### Deploy TTS Service:

Repeat the same steps with:
- **Name**: `tts-service`
- **Root Directory**: `services/tts-service`
- Different `X_API_KEY`

### Test Production:

```bash
# Replace with your actual URLs and API keys
STT_URL="https://your-stt-service.onrender.com"
TTS_URL="https://your-tts-service.onrender.com"
API_KEY="your-api-key"

# Test TTS
curl -X POST "$TTS_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d '{"text": "Hello from production"}' \
  | jq -r '.audio_base64' | base64 -d > prod_output.wav

# Test STT
curl -X POST "$STT_URL/v1/stt" \
  -H "x-api-key: $API_KEY" \
  -F "file=@prod_output.wav"
```

## 🎉 You're Done!

Your microservices are now:
- ✅ Running locally
- ✅ Tested and working
- ✅ Deployed to production

## Next Steps

1. **Integrate with your app**: Use the production URLs in your frontend
2. **Monitor**: Check Render dashboard for metrics and logs
3. **Customize**: Adjust rate limits, models, or add features
4. **Scale**: Upgrade plans or add more instances as needed

## Quick Reference

### Local URLs
- STT: http://localhost:8081
- TTS: http://localhost:8082
- Docs: http://localhost:8081/docs and http://localhost:8082/docs

### API Key (local)
```
dev-secret-key
```

### Production URLs
```
https://your-stt-service.onrender.com
https://your-tts-service.onrender.com
```

### Common Commands

```bash
# Stop services
docker-compose down

# View logs
docker-compose logs -f

# Restart
docker-compose restart

# Rebuild
docker-compose up --build
```

## Need Help?

- 📖 **Quick Start**: [QUICK_START.md](QUICK_START.md)
- 🚀 **Deployment**: [DEPLOYMENT.md](DEPLOYMENT.md)
- ✅ **Checklist**: [DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)
- 🏗️ **Architecture**: [ARCHITECTURE.md](ARCHITECTURE.md)
- 📋 **Summary**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

## Troubleshooting

**Services won't start?**
- Check Docker is running: `docker ps`
- Check logs: `docker-compose logs`

**Out of memory?**
- Use smaller model: Change `MODEL_NAME=tiny` in docker-compose.yml

**Slow responses?**
- First request is slower (model loading)
- CPU inference takes time (expected)

**Can't connect?**
- Check ports 8081/8082 are free
- Verify services are running: `docker-compose ps`

## Support

- GitHub Issues: Report bugs or ask questions
- Documentation: Check the comprehensive docs in this repo
- Render Support: support@render.com

---

**Happy coding! 🎊**
