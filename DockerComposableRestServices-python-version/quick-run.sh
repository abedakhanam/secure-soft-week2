#!/bin/bash

# Quick Build, Test & Run Script
# Simple version for rapid development

set -e

echo "🚀 Quick Build, Test & Run - Docker Composable REST Services"
echo "============================================================"

# Clean up
echo "🧹 Cleaning up..."
docker-compose down --remove-orphans 2>/dev/null || true

# Build
echo "🔨 Building..."
if [ -f "./build.sh" ]; then
    ./build.sh
else
    docker-compose build
fi

# Start
echo "▶️  Starting services..."
docker-compose up -d

# Wait for services
echo "⏳ Waiting for services..."
timeout=30
count=0
while [ $count -lt $timeout ]; do
    if curl -s "http://localhost:8080/api/v1/health" >/dev/null 2>&1 && \
       curl -s "http://localhost:8081/api/v1/health" >/dev/null 2>&1; then
        echo "✅ Services are ready!"
        break
    fi
    echo -n "."
    sleep 1
    count=$((count + 1))
done

if [ $count -eq $timeout ]; then
    echo "❌ Services failed to start"
    docker-compose logs
    exit 1
fi

# Quick test
echo "🧪 Quick test..."
response=$(curl -s -X POST "http://localhost:8080/api/v1/send-message?message=Quick%20Test")
if echo "$response" | grep -q '"success":true'; then
    echo "✅ Basic functionality test passed"
else
    echo "❌ Basic functionality test failed"
    echo "Response: $response"
fi

# Run full test suite if available
if [ -f "./test-api.sh" ]; then
    echo "🧪 Running full test suite..."
    ./test-api.sh
fi

# Status
echo "📊 Status:"
docker-compose ps

echo ""
echo "🎉 Ready! Services available at:"
echo "   • Service A: http://localhost:8080/docs"
echo "   • Service B: http://localhost:8081/docs"
echo ""
echo "To stop: docker-compose down"
