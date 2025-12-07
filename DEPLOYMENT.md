# Deployment Guide - Render

Complete guide for deploying STT and TTS services to separate Render accounts.

## Prerequisites

- GitHub account with repository pushed
- Two Render accounts (or one account for both services)
- API keys for authentication

## Option 1: Deploy via Render Dashboard (Recommended)

### Deploy STT Service

1. **Login to Render Account A**
   - Go to https://render.com
   - Sign in or create account

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Grant Render access to the repository

3. **Configure Service**
   - **Name**: `stt-service` (or your preferred name)
   - **Region**: Choose closest to your users
   - **Branch**: `main`
   - **Root Directory**: `services/stt-service`
   - **Environment**: Docker
   - **Instance Type**: Starter ($7/month, 2GB RAM)

4. **Environment Variables**
   Add these in the "Environment" section:
   ```
   X_API_KEY=<generate-secure-random-key>
   MODEL_NAME=base
   PORT=8080
   ```
   
   To generate a secure API key:
   ```bash
   openssl rand -hex 32
   ```

5. **Advanced Settings**
   - **Health Check Path**: `/health`
   - **Auto-Deploy**: Yes (recommended)

6. **Deploy**
   - Click "Create Web Service"
   - Wait 5-10 minutes for first deployment
   - Model will download on first startup (~1-2 minutes)

7. **Verify Deployment**
   ```bash
   curl https://your-stt-service.onrender.com/health
   ```

### Deploy TTS Service

1. **Login to Render Account B** (or same account)
   - Use different account if you want separate billing
   - Or use same account with different service name

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect same GitHub repository

3. **Configure Service**
   - **Name**: `tts-service`
   - **Region**: Choose closest to your users
   - **Branch**: `main`
   - **Root Directory**: `services/tts-service`
   - **Environment**: Docker
   - **Instance Type**: Starter ($7/month, 2GB RAM)

4. **Environment Variables**
   ```
   X_API_KEY=<generate-different-secure-key>
   MODEL_NAME=tts_models/en/ljspeech/glow-tts
   PORT=8080
   ```

5. **Advanced Settings**
   - **Health Check Path**: `/health`
   - **Auto-Deploy**: Yes

6. **Deploy**
   - Click "Create Web Service"
   - Wait 5-10 minutes for first deployment
   - TTS model will download on first startup (~2-3 minutes)

7. **Verify Deployment**
   ```bash
   curl https://your-tts-service.onrender.com/health
   ```

## Option 2: Deploy via render.yaml (Blueprint)

Each service folder contains a `render.yaml` file for automated deployment.

### Using Blueprint

1. **Login to Render**
2. **New → Blueprint**
3. **Connect Repository**
4. **Select render.yaml location**:
   - For STT: `services/stt-service/render.yaml`
   - For TTS: `services/tts-service/render.yaml`
5. **Review and Deploy**

## Post-Deployment Configuration

### 1. Custom Domain (Optional)

In Render dashboard:
- Go to service → Settings → Custom Domain
- Add your domain (e.g., `stt.yourdomain.com`)
- Update DNS records as instructed
- SSL certificate auto-provisioned

### 2. Scaling

For higher traffic:
- **Vertical**: Upgrade to Standard plan (4GB RAM)
- **Horizontal**: Enable auto-scaling (Pro plan)

### 3. Monitoring

Enable in Render dashboard:
- **Metrics**: CPU, Memory, Request rate
- **Logs**: Real-time log streaming
- **Alerts**: Set up email/Slack notifications

### 4. Environment Management

Best practices:
- Use different API keys for each environment
- Set up staging services for testing
- Use Render environment groups for shared configs

## Testing Deployed Services

### Test STT Service

```bash
# Set your service URL and API key
STT_URL="https://your-stt-service.onrender.com"
API_KEY="your-api-key"

# Health check
curl "$STT_URL/health"

# Transcribe audio
curl -X POST "$STT_URL/v1/stt" \
  -H "x-api-key: $API_KEY" \
  -F "file=@test.wav"
```

### Test TTS Service

```bash
# Set your service URL and API key
TTS_URL="https://your-tts-service.onrender.com"
API_KEY="your-api-key"

# Health check
curl "$TTS_URL/health"

# Generate speech
curl -X POST "$TTS_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d '{"text": "Hello from Render"}' \
  | jq -r '.audio_base64' | base64 -d > output.wav
```

## Cost Estimation

### Per Service (Render Starter Plan)

- **Monthly Cost**: $7/service
- **Total for Both**: $14/month
- **Includes**:
  - 2GB RAM
  - 1 CPU core
  - 100GB bandwidth
  - Automatic SSL
  - DDoS protection

### Free Tier Limitations

- 512MB RAM (too small for models)
- Services sleep after 15 min inactivity
- Not recommended for production

## Troubleshooting

### Service Won't Start

**Symptom**: Build succeeds but service crashes

**Solutions**:
1. Check logs in Render dashboard
2. Verify environment variables are set
3. Ensure sufficient memory (upgrade to Starter)
4. Try smaller model (whisper-tiny, not base)

### Model Loading Timeout

**Symptom**: Health check fails, 503 errors

**Solutions**:
1. Increase health check timeout in Render settings
2. Model downloads on first start (wait 2-5 minutes)
3. Check logs for download progress
4. Verify internet connectivity from container

### Out of Memory

**Symptom**: Service crashes with OOM error

**Solutions**:
1. Upgrade to Standard plan (4GB RAM)
2. Use smaller model:
   - STT: `MODEL_NAME=tiny`
   - TTS: Use lighter model
3. Reduce concurrent requests (rate limiting)

### Slow Response Times

**Symptom**: Requests take >30 seconds

**Solutions**:
1. CPU-only inference is slower (expected)
2. Keep audio files under 1 minute
3. Keep text under 500 characters
4. Consider GPU instance (not available on Render)
5. Implement request queuing

### Authentication Errors

**Symptom**: 401 Unauthorized

**Solutions**:
1. Verify `X_API_KEY` environment variable is set
2. Check API key in request header matches
3. Ensure header name is `x-api-key` (lowercase)

## Security Checklist

- [ ] Set strong API keys (32+ random characters)
- [ ] Enable HTTPS (automatic on Render)
- [ ] Configure CORS for your frontend domains
- [ ] Set up rate limiting (already configured)
- [ ] Monitor logs for suspicious activity
- [ ] Rotate API keys periodically
- [ ] Use different keys for each environment
- [ ] Don't commit API keys to Git

## Maintenance

### Updates

When you push to GitHub:
1. Render auto-deploys (if enabled)
2. Zero-downtime deployment
3. Automatic rollback on failure

### Manual Deploy

In Render dashboard:
- Go to service → Manual Deploy
- Select branch/commit
- Click "Deploy"

### Rollback

If deployment fails:
- Render automatically rolls back
- Or manually select previous deployment

## Monitoring & Logs

### View Logs

```bash
# Via Render dashboard
# Services → [service-name] → Logs

# Or use Render CLI
render logs -s stt-service --tail
```

### Metrics to Monitor

- **Response Time**: Should be <10s for STT, <5s for TTS
- **Error Rate**: Should be <1%
- **Memory Usage**: Should stay under 80%
- **CPU Usage**: Will spike during processing (normal)

## Support Resources

- **Render Docs**: https://render.com/docs
- **Render Community**: https://community.render.com
- **Service Status**: https://status.render.com
- **Support**: support@render.com

## Next Steps

1. ✅ Deploy both services
2. ✅ Test endpoints
3. ✅ Set up monitoring
4. ✅ Configure custom domains (optional)
5. ✅ Integrate with your application
6. ✅ Set up staging environment
7. ✅ Configure CI/CD (GitHub Actions included)
