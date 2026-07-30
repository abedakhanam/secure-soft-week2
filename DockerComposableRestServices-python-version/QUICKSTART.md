# Quick Start Guide - Python Docker Composable REST Services

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Docker and Docker Compose installed
- Python 3.9+ (optional, for local development)

### 1. Build and Start Services
```bash
cd python-version
./build.sh
docker-compose up -d
```

### 2. Test the Communication
```bash
# Check services are healthy
curl http://localhost:8080/api/v1/health
curl http://localhost:8081/api/v1/health

# Send encrypted message
curl -X POST "http://localhost:8080/api/v1/send-message?message=Hello%20Python%20World"

# Check last received message
curl http://localhost:8081/api/v1/last-message
```

### 3. Run Automated Tests
```bash
./test-api.sh
```

## 📖 API Documentation

Access interactive API documentation:
- Service A: http://localhost:8080/docs
- Service B: http://localhost:8081/docs

## 🔧 Development

### Local Development Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Test encryption module
python test_encryption.py

# Start Service B (in one terminal)
cd service-b
python main.py

# Start Service A (in another terminal)  
cd service-a
python main.py
```

### Key Features Tested
- ✅ AES-256-GCM encryption/decryption
- ✅ REST API communication between services
- ✅ Health checks and monitoring
- ✅ Docker containerization
- ✅ Error handling and logging

## 🛑 Stopping Services
```bash
docker-compose down
```

## 📊 Monitoring
```bash
# View logs
docker-compose logs -f

# Check specific service
docker-compose logs -f service-a
docker-compose logs -f service-b
```

## 🔍 Troubleshooting

### Common Issues
1. **Port conflicts**: Ensure ports 8080 and 8081 are available
2. **Docker not running**: Start Docker daemon
3. **Import errors**: Install dependencies with `pip install -r requirements.txt`

### Debug Mode
```bash
# View detailed logs
docker-compose logs -f

# Restart services
docker-compose restart

# Rebuild images
docker-compose build --no-cache
```
