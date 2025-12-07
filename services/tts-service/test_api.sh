#!/bin/bash

# Test script for TTS service
# Usage: ./test_api.sh [base_url] [api_key]

BASE_URL=${1:-"http://localhost:8080"}
API_KEY=${2:-"dev-secret-key"}

echo "Testing TTS Service at $BASE_URL"
echo "=================================="

# Test health endpoint
echo -e "\n1. Testing /health endpoint..."
curl -s "$BASE_URL/health" | jq .

# Test TTS endpoint
echo -e "\n2. Testing /v1/tts endpoint..."
curl -X POST "$BASE_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d '{
    "text": "Hello world, this is a test of the text to speech service.",
    "format": "wav"
  }' | jq 'del(.audio_base64) | . + {"audio_base64": "... (truncated)"}'

# Save audio to file
echo -e "\n3. Generating and saving audio file..."
curl -X POST "$BASE_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d '{"text": "Testing audio generation"}' \
  -s | jq -r '.audio_base64' | base64 -d > output_test.wav

if [ -f "output_test.wav" ]; then
    echo "✅ Audio saved to output_test.wav"
    ls -lh output_test.wav
else
    echo "❌ Failed to save audio"
fi

# Test without API key (should fail)
echo -e "\n4. Testing authentication (should fail)..."
curl -X POST "$BASE_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -d '{"text": "Test"}' \
  -w "\nHTTP Status: %{http_code}\n"

# Test empty text (should fail)
echo -e "\n5. Testing validation (empty text, should fail)..."
curl -X POST "$BASE_URL/v1/tts" \
  -H "Content-Type: application/json" \
  -H "x-api-key: $API_KEY" \
  -d '{"text": ""}' \
  -w "\nHTTP Status: %{http_code}\n"

echo -e "\n✅ Tests completed!"
