#!/bin/bash

# Test script for STT service
# Usage: ./test_api.sh [base_url] [api_key]

BASE_URL=${1:-"http://localhost:8080"}
API_KEY=${2:-"dev-secret-key"}

echo "Testing STT Service at $BASE_URL"
echo "=================================="

# Test health endpoint
echo -e "\n1. Testing /health endpoint..."
curl -s "$BASE_URL/health" | jq .

# Test STT endpoint (requires audio file)
echo -e "\n2. Testing /v1/stt endpoint..."
if [ -f "test_audio.wav" ]; then
    curl -X POST "$BASE_URL/v1/stt" \
      -H "x-api-key: $API_KEY" \
      -F "file=@test_audio.wav" \
      -F "language=en" | jq .
else
    echo "⚠️  test_audio.wav not found. Skipping STT test."
    echo "   Create a test audio file to test transcription."
fi

# Test without API key (should fail)
echo -e "\n3. Testing authentication (should fail)..."
if [ -f "test_audio.wav" ]; then
    curl -X POST "$BASE_URL/v1/stt" \
      -F "file=@test_audio.wav" \
      -w "\nHTTP Status: %{http_code}\n"
fi

echo -e "\n✅ Tests completed!"
