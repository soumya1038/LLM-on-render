# Deployment Checklist

Use this checklist to ensure successful deployment of both services.

## Pre-Deployment

### Repository Setup
- [ ] Code pushed to GitHub
- [ ] Repository is public or Render has access
- [ ] All files committed (check `git status`)
- [ ] `.gitignore` excludes sensitive files
- [ ] No API keys or secrets in code

### Local Testing
- [ ] Both services run locally via Docker Compose
- [ ] Health checks return 200 OK
- [ ] STT transcription works with test audio
- [ ] TTS generation works with test text
- [ ] Authentication works (API key required)
- [ ] Rate limiting works (test with multiple requests)

### Documentation Review
- [ ] Read [DEPLOYMENT.md](DEPLOYMENT.md)
- [ ] Understand environment variables needed
- [ ] Know which models to use
- [ ] Understand resource requirements

## Render Account Setup

### Account A (STT Service)
- [ ] Render account created/logged in
- [ ] Payment method added (for Starter plan)
- [ ] GitHub connected to Render
- [ ] Repository access granted

### Account B (TTS Service) - Optional separate account
- [ ] Second Render account created (if using separate accounts)
- [ ] Payment method added
- [ ] GitHub connected
- [ ] Repository access granted

## STT Service Deployment

### Create Service
- [ ] New Web Service created
- [ ] Repository connected
- [ ] Branch selected: `main`
- [ ] Root Directory set: `services/stt-service`
- [ ] Environment: Docker
- [ ] Region selected
- [ ] Instance Type: Starter (2GB RAM minimum)

### Environment Variables
- [ ] `X_API_KEY` set (generate with `openssl rand -hex 32`)
- [ ] `MODEL_NAME` set to `base` (or `tiny` for lower memory)
- [ ] `PORT` set to `8080`
- [ ] All variables saved

### Advanced Settings
- [ ] Health Check Path: `/health`
- [ ] Auto-Deploy: Enabled
- [ ] Docker Command: Default (uses CMD from Dockerfile)

### Deploy & Verify
- [ ] "Create Web Service" clicked
- [ ] Build logs show no errors
- [ ] Deployment successful (green status)
- [ ] Service URL noted: `https://__________.onrender.com`
- [ ] Health check passes: `curl https://your-service.onrender.com/health`
- [ ] Model loaded (check logs or health response)

### Test STT Service
```bash
STT_URL="https://your-stt-service.onrender.com"
API_KEY="your-api-key"

# Health check
curl "$STT_URL/health"

# Test transcription
curl -X POST "$STT_URL/v1/stt" \
  -H "x-api-key: $API_KEY" \
  -F "file=@test.wav"
```

- [ ] Health check returns `{"status": "ok", "ready": true}`
- [ ] Transcription works with test audio
- [ ] Response time acceptable (<30s for short audio)
- [ ] Authentication works (401 without API key)

## TTS Service Deployment

### Create Service
- [ ] New Web Service created (in Account B or same account)
- [ ] Repository connected
- [ ] Branch selected: `main`
- [ ] Root Directory set: `services/tts-service`
- [ ] Environment: Docker
- [ ] Region selected
- [ ] Instance Type: Starter (2GB RAM minimum)

### Environment Variables
- [ ] `X_API_KEY` set (different from STT key)
- [ ] `MODEL_NAME` set to `tts_models/en/ljspeech/glow-tts`
- [ ] `PORT` set to `8080`
- [ ] All variables saved

### Advanced Settings
- [ ] Health Check Path: `/health`
- [ ] Auto-Deploy: Enabled
- [ ] Docker Command: Default

### Deploy & Verify
- [ ] "Create Web Service" clicked
- [ ] Build logs show no errors
- [ ] Deployment successful (green status)
- [ ] Service URL noted: `https://__________.onrender.com`
- [ ] Health check passes
- [ ] Model loaded

### Test TTS Service
```bash
TTS_URL="https://your-tts-service.onrender.com"
API_KEY="your-api-key"

# Health check
curl "$TTS_URL/health"

# Test generation
curl -X POST "$TTS_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d '{"text": "Hello from Render"}' \
  | jq -r '.audio_base64' | base64 -d > test.wav
```

- [ ] Health check returns `{"status": "ok", "ready": true}`
- [ ] Audio generation works
- [ ] Generated audio file is valid
- [ ] Response time acceptable (<10s for short text)
- [ ] Authentication works

## Post-Deployment

### Documentation
- [ ] Service URLs documented
- [ ] API keys stored securely (password manager)
- [ ] Team members have access to credentials
- [ ] API documentation shared with frontend team

### Monitoring Setup
- [ ] Render dashboard bookmarked
- [ ] Email notifications enabled
- [ ] Slack/Discord webhooks configured (optional)
- [ ] Log retention understood

### Integration
- [ ] Frontend team has service URLs
- [ ] Frontend team has API keys
- [ ] CORS configured for frontend domains
- [ ] Integration tested end-to-end

### Security Review
- [ ] API keys are strong (32+ characters)
- [ ] API keys not committed to Git
- [ ] Different keys for STT and TTS
- [ ] HTTPS enabled (automatic on Render)
- [ ] Rate limiting tested and working

### Performance Baseline
- [ ] Response times measured and documented
- [ ] Memory usage checked in Render dashboard
- [ ] CPU usage checked
- [ ] Concurrent request handling tested

## Optional Enhancements

### Custom Domains
- [ ] Domain purchased
- [ ] DNS configured
- [ ] Custom domain added in Render
- [ ] SSL certificate provisioned

### Staging Environment
- [ ] Staging services created
- [ ] Different API keys for staging
- [ ] Staging URLs documented

### Monitoring & Alerts
- [ ] Uptime monitoring configured (UptimeRobot, etc.)
- [ ] Error rate alerts set up
- [ ] Performance degradation alerts configured

### CI/CD
- [ ] GitHub Actions workflow tested
- [ ] Auto-deploy working on push to main
- [ ] Build notifications configured

## Troubleshooting Checklist

If deployment fails, check:

- [ ] Root Directory is correct
- [ ] Dockerfile exists in root directory
- [ ] requirements.txt exists
- [ ] Environment variables are set
- [ ] Sufficient memory allocated (2GB minimum)
- [ ] Build logs for specific errors
- [ ] Model download completed (check logs)

If service is slow:

- [ ] Using recommended models (base/tiny for STT, glow-tts for TTS)
- [ ] Not using free tier (too small)
- [ ] Audio files are reasonable size (<5MB)
- [ ] Text is reasonable length (<1000 chars)

If authentication fails:

- [ ] `X_API_KEY` environment variable is set
- [ ] Header name is `x-api-key` (lowercase)
- [ ] API key matches in request and environment

## Success Criteria

Both services are successfully deployed when:

- ✅ Health checks return 200 OK
- ✅ Models are loaded and ready
- ✅ API endpoints respond correctly
- ✅ Authentication works
- ✅ Rate limiting works
- ✅ Response times are acceptable
- ✅ No errors in logs
- ✅ Services accessible via HTTPS
- ✅ Integration with frontend works

## Cost Tracking

Monthly costs:
- STT Service (Starter): $7/month
- TTS Service (Starter): $7/month
- **Total**: $14/month

- [ ] Billing alerts set up
- [ ] Usage monitored
- [ ] Budget approved

## Maintenance Schedule

- [ ] Weekly: Check logs for errors
- [ ] Weekly: Review performance metrics
- [ ] Monthly: Review costs and usage
- [ ] Monthly: Update dependencies (if needed)
- [ ] Quarterly: Rotate API keys
- [ ] Quarterly: Review and optimize

## Emergency Contacts

Document these for your team:

- Render Support: support@render.com
- Render Status: https://status.render.com
- Team Lead: _______________
- DevOps Contact: _______________

## Rollback Plan

If deployment fails:

1. [ ] Check Render dashboard for errors
2. [ ] Review recent commits
3. [ ] Use Render's manual deploy to previous version
4. [ ] Or revert Git commit and redeploy
5. [ ] Notify team of rollback

## Sign-Off

- [ ] Deployment completed by: _______________
- [ ] Date: _______________
- [ ] Verified by: _______________
- [ ] Production ready: YES / NO

---

**Congratulations! Your microservices are deployed! 🎉**

Save this checklist for future deployments and updates.
