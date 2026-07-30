# Project Build, Test & Run Scripts

This directory contains comprehensive automation scripts for building, testing, and running the Docker Composable REST Services project.

## Available Scripts

### 1. `run-project.sh` - Comprehensive Automation

**Main script for complete project lifecycle management.**

#### Usage:
```bash
./run-project.sh [action]
```

#### Available Actions:

- **`run` or `all`** (default): Complete workflow - clean, build, start, test, and monitor
- **`clean`**: Clean up containers and images
- **`build`**: Build Docker images only
- **`start`**: Start services only
- **`test`**: Run tests only (requires running services)
- **`stop`**: Stop all services
- **`status`**: Show current system status
- **`help`**: Show help message

#### Examples:
```bash
# Complete workflow (default)
./run-project.sh

# Build only
./run-project.sh build

# Run tests only
./run-project.sh test

# Stop services
./run-project.sh stop

# Show status
./run-project.sh status
```

#### Features:
- ✅ **Comprehensive testing** - 7 different test categories
- ✅ **Health monitoring** - Continuous service health checks
- ✅ **Error handling** - Graceful error handling and reporting
- ✅ **Resource monitoring** - Docker stats and container status
- ✅ **Color-coded output** - Easy-to-read status messages
- ✅ **Prerequisite checking** - Validates Docker, Docker Compose, and curl
- ✅ **Automatic cleanup** - Cleans up on exit

### 2. `quick-run.sh` - Fast Development

**Simplified script for rapid development cycles.**

#### Usage:
```bash
./quick-run.sh
```

#### Features:
- ⚡ **Fast execution** - Minimal setup time
- 🧪 **Basic testing** - Quick functionality verification
- 📊 **Status display** - Shows service URLs and status
- 🔄 **Integration** - Automatically runs existing test scripts

## Test Coverage

Both scripts include comprehensive testing:

1. **Health Checks** - Verify both services are responsive
2. **Basic Message Sending** - Test encrypted message transmission
3. **Message Retrieval** - Verify message storage and retrieval
4. **Broadcast Functionality** - Test broadcast message distribution
5. **Special Characters** - Test handling of special characters and encoding
6. **Message Statistics** - Verify message counting and statistics
7. **Performance Testing** - Multiple concurrent request handling

## Service URLs

After running either script, services will be available at:

- **Service A API Documentation**: http://localhost:8080/docs
- **Service B API Documentation**: http://localhost:8081/docs
- **Service A Health**: http://localhost:8080/api/v1/health
- **Service B Health**: http://localhost:8081/api/v1/health

## Prerequisites

- Docker and Docker Compose installed
- curl (for testing)
- Bash shell (macOS/Linux)

## Docker Compose Improvements

The `docker-compose.yml` has been updated with:

- ✅ **Fixed health checks** - Using Python urllib instead of curl (not available in slim containers)
- ✅ **Removed deprecated version field** - Modern Docker Compose syntax
- ✅ **Optimized networking** - Custom bridge network for service communication

## Script Output

Both scripts provide:
- 🎨 **Color-coded status messages**
- 📊 **Detailed test results**
- 📈 **Resource usage statistics**
- 🔍 **Container logs and status**
- ⚡ **Performance metrics**

## Troubleshooting

If services fail to start:

1. **Check logs**: `docker-compose logs`
2. **Verify ports**: Ensure ports 8080 and 8081 are available
3. **Clean rebuild**: `./run-project.sh clean && ./run-project.sh build`
4. **Manual testing**: Use the individual commands from the scripts

## Integration with Existing Scripts

Both scripts automatically detect and use:
- `./build.sh` - If present, uses for building
- `./test-api.sh` - If present, runs additional tests

This ensures compatibility with your existing workflow while adding comprehensive automation.
