# Docker Composable Python REST Services

This project demonstrates two Python FastAPI microservices that communicate with each other via encrypted REST API calls using AES-256-GCM encryption. This is a Python port of the Java Spring Boot version.

## Architecture

```
┌─────────────┐    Encrypted     ┌─────────────┐
│   Service A │ ───────────────► │   Service B │
│  (Port 8080)│    Messages     │  (Port 8081)│
└─────────────┘                  └─────────────┘
```

## Features

- **AES-256-GCM Encryption**: Secure inter-service communication
- **FastAPI**: Modern Python REST framework with automatic docs
- **Docker Compose**: Easy containerized deployment
- **Health Checks**: Built-in monitoring endpoints
- **Async Support**: Non-blocking request handling

## Quick Start

1. **Build and start services:**
```bash
cd python-version
./build.sh
docker-compose up -d
```

2. **Test the communication:**
```bash
# Send encrypted message
curl -X POST "http://localhost:8080/api/v1/send-message?message=Hello%20Python%20World"

# Check last message
curl http://localhost:8081/api/v1/last-message
```

## API Endpoints

### Service A (Port 8080)
- `GET /api/v1/health` - Health check
- `POST /api/v1/send-message?message={text}` - Send encrypted message
- `POST /api/v1/broadcast?message={text}` - Send broadcast message

### Service B (Port 8081)
- `GET /api/v1/health` - Health check  
- `POST /api/v1/receive-message` - Receive encrypted message
- `GET /api/v1/last-message` - Get last processed message

## Project Structure

```
python-version/
├── docker-compose.yml
├── build.sh
├── shared/
│   ├── __init__.py
│   ├── encryption.py
│   └── models.py
├── service-a/
│   ├── Dockerfile
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   └── requirements.txt
└── service-b/
    ├── Dockerfile
    ├── main.py
    ├── models.py
    ├── services.py
    └── requirements.txt
```
