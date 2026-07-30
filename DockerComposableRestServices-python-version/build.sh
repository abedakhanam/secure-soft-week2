#!/bin/bash

# Build script for Python Docker Composable REST Services
# This script builds the Docker images for both services

set -e  # Exit on any error

echo "🐍 Building Python Docker Composable REST Services..."
echo "=================================================="

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Error: Docker is not running. Please start Docker and try again."
    exit 1
fi

# Check if docker-compose is available
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Error: docker-compose is not installed. Please install docker-compose and try again."
    exit 1
fi

echo "🔧 Building Docker images..."

# Build the services using docker-compose
docker-compose build --no-cache

if [ $? -eq 0 ]; then
    echo "✅ Build completed successfully!"
    echo ""
    echo "📋 Next steps:"
    echo "  1. Start services: docker-compose up -d"
    echo "  2. Check health: curl http://localhost:8080/api/v1/health"
    echo "  3. Send message: curl -X POST \"http://localhost:8080/api/v1/send-message?message=Hello%20Python\""
    echo "  4. Check last message: curl http://localhost:8081/api/v1/last-message"
    echo ""
    echo "🔍 View logs: docker-compose logs -f"
    echo "🛑 Stop services: docker-compose down"
else
    echo "❌ Build failed! Please check the error messages above."
    exit 1
fi
