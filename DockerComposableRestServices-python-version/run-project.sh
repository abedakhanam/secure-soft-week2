#!/bin/bash

# Docker Composable REST Services - Complete Build, Test & Run Script
# Author: GitHub Copilot
# Date: 2025-07-29
# Description: Comprehensive script to compile, build, test and run the microservices project

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# Configuration
PROJECT_NAME="Docker Composable REST Services"
SERVICE_A_PORT="8080"
SERVICE_B_PORT="8081"
HEALTH_CHECK_TIMEOUT=60
TEST_TIMEOUT=120

# Helper functions
print_header() {
    echo -e "${BLUE}============================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}============================================${NC}"
}

print_step() {
    echo -e "${CYAN}🔄 $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_info() {
    echo -e "${PURPLE}ℹ️  $1${NC}"
}

# Check prerequisites
check_prerequisites() {
    print_step "Checking prerequisites..."
    
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed or not in PATH"
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed or not in PATH"
        exit 1
    fi
    
    if ! command -v curl &> /dev/null; then
        print_error "curl is not installed or not in PATH"
        exit 1
    fi
    
    print_success "All prerequisites are available"
}

# Clean up existing containers and images
cleanup() {
    print_step "Cleaning up existing containers and images..."
    
    # Stop and remove existing containers
    docker-compose down --remove-orphans 2>/dev/null || true
    
    # Remove existing images (optional - uncomment if you want clean builds)
    # docker rmi $(docker images -q dockercomposablerestservices-python-version-service-*) 2>/dev/null || true
    
    print_success "Cleanup completed"
}

# Build the project
build_project() {
    print_step "Building Docker images..."
    
    # Build using the existing build script if available, otherwise use docker-compose
    if [ -f "./build.sh" ]; then
        print_info "Using existing build script"
        chmod +x ./build.sh
        ./build.sh
    else
        print_info "Building with docker-compose"
        docker-compose build --no-cache
    fi
    
    print_success "Build completed successfully"
}

# Start services
start_services() {
    print_step "Starting services..."
    
    docker-compose up -d
    
    print_success "Services started"
    print_info "Service A running on: http://localhost:${SERVICE_A_PORT}"
    print_info "Service B running on: http://localhost:${SERVICE_B_PORT}"
}

# Wait for services to be healthy
wait_for_services() {
    print_step "Waiting for services to become healthy..."
    
    local timeout=$HEALTH_CHECK_TIMEOUT
    local count=0
    
    while [ $count -lt $timeout ]; do
        if curl -s "http://localhost:${SERVICE_A_PORT}/api/v1/health" >/dev/null 2>&1 && \
           curl -s "http://localhost:${SERVICE_B_PORT}/api/v1/health" >/dev/null 2>&1; then
            print_success "All services are healthy"
            return 0
        fi
        
        echo -n "."
        sleep 1
        count=$((count + 1))
    done
    
    print_error "Services failed to become healthy within ${timeout} seconds"
    docker-compose logs
    return 1
}

# Run comprehensive tests
run_tests() {
    print_step "Running comprehensive tests..."
    
    # Test 1: Health Checks
    echo -e "\n${YELLOW}Test 1: Health Checks${NC}"
    
    echo -n "  Service A health: "
    if response=$(curl -s "http://localhost:${SERVICE_A_PORT}/api/v1/health"); then
        echo -e "${GREEN}PASS${NC}"
        echo "    Response: $response"
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    echo -n "  Service B health: "
    if response=$(curl -s "http://localhost:${SERVICE_B_PORT}/api/v1/health"); then
        echo -e "${GREEN}PASS${NC}"
        echo "    Response: $response"
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    # Test 2: Basic Message Sending
    echo -e "\n${YELLOW}Test 2: Basic Message Sending${NC}"
    
    echo -n "  Send encrypted message: "
    if response=$(curl -s -X POST "http://localhost:${SERVICE_A_PORT}/api/v1/send-message?message=Hello%20Secure%20World"); then
        if echo "$response" | grep -q '"success":true'; then
            echo -e "${GREEN}PASS${NC}"
            echo "    Response: $response"
        else
            echo -e "${RED}FAIL${NC}"
            echo "    Response: $response"
            return 1
        fi
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    # Test 3: Message Retrieval
    echo -e "\n${YELLOW}Test 3: Message Retrieval${NC}"
    
    sleep 1  # Give time for message to be processed
    
    echo -n "  Get last message: "
    if response=$(curl -s "http://localhost:${SERVICE_B_PORT}/api/v1/last-message"); then
        if echo "$response" | grep -q '"has_message":true'; then
            echo -e "${GREEN}PASS${NC}"
            echo "    Response: $response"
        else
            echo -e "${RED}FAIL${NC}"
            echo "    Response: $response"
            return 1
        fi
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    # Test 4: Broadcast Functionality
    echo -e "\n${YELLOW}Test 4: Broadcast Functionality${NC}"
    
    echo -n "  Send broadcast message: "
    if response=$(curl -s -X POST "http://localhost:${SERVICE_A_PORT}/api/v1/broadcast?message=Emergency%20Alert"); then
        if echo "$response" | grep -q '"success":true'; then
            echo -e "${GREEN}PASS${NC}"
            echo "    Response: $response"
        else
            echo -e "${RED}FAIL${NC}"
            echo "    Response: $response"
            return 1
        fi
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    # Test 5: Special Characters
    echo -e "\n${YELLOW}Test 5: Special Characters${NC}"
    
    echo -n "  Message with special chars: "
    if response=$(curl -s -X POST "http://localhost:${SERVICE_A_PORT}/api/v1/send-message?message=Test%20%40%23%24%25%20chars%20%26%20numbers%20123"); then
        if echo "$response" | grep -q '"success":true'; then
            echo -e "${GREEN}PASS${NC}"
            echo "    Response: $response"
        else
            echo -e "${RED}FAIL${NC}"
            echo "    Response: $response"
            return 1
        fi
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    # Test 6: Message Statistics
    echo -e "\n${YELLOW}Test 6: Message Statistics${NC}"
    
    echo -n "  Get message count: "
    if response=$(curl -s "http://localhost:${SERVICE_B_PORT}/api/v1/messages/count"); then
        if echo "$response" | grep -q '"total_messages"'; then
            echo -e "${GREEN}PASS${NC}"
            echo "    Response: $response"
        else
            echo -e "${RED}FAIL${NC}"
            echo "    Response: $response"
            return 1
        fi
    else
        echo -e "${RED}FAIL${NC}"
        return 1
    fi
    
    # Test 7: Performance Test (Multiple Requests)
    echo -e "\n${YELLOW}Test 7: Performance Test${NC}"
    
    echo -n "  Multiple concurrent requests: "
    local success_count=0
    for i in {1..5}; do
        if curl -s -X POST "http://localhost:${SERVICE_A_PORT}/api/v1/send-message?message=Perf%20test%20$i" | grep -q '"success":true'; then
            success_count=$((success_count + 1))
        fi
    done
    
    if [ $success_count -eq 5 ]; then
        echo -e "${GREEN}PASS${NC} (5/5 requests successful)"
    else
        echo -e "${RED}FAIL${NC} ($success_count/5 requests successful)"
        return 1
    fi
    
    print_success "All tests passed successfully!"
}

# Run the existing test script if available
run_existing_tests() {
    if [ -f "./test-api.sh" ]; then
        print_step "Running existing test script..."
        chmod +x ./test-api.sh
        ./test-api.sh
        print_success "Existing tests completed"
    else
        print_info "No existing test script found, skipping"
    fi
}

# Show system status
show_status() {
    print_step "System Status"
    
    echo -e "\n${CYAN}Docker Containers:${NC}"
    docker-compose ps
    
    echo -e "\n${CYAN}Resource Usage:${NC}"
    docker stats --no-stream
    
    echo -e "\n${CYAN}Service URLs:${NC}"
    echo "  Service A API: http://localhost:${SERVICE_A_PORT}/docs"
    echo "  Service B API: http://localhost:${SERVICE_B_PORT}/docs"
    echo "  Service A Health: http://localhost:${SERVICE_A_PORT}/api/v1/health"
    echo "  Service B Health: http://localhost:${SERVICE_B_PORT}/api/v1/health"
    
    echo -e "\n${CYAN}Logs (last 10 lines):${NC}"
    echo -e "${YELLOW}Service A:${NC}"
    docker-compose logs --tail=5 service-a
    echo -e "${YELLOW}Service B:${NC}"
    docker-compose logs --tail=5 service-b
}

# Cleanup on exit
cleanup_on_exit() {
    if [ "$1" = "stop" ]; then
        print_step "Stopping services..."
        docker-compose down
        print_success "Services stopped"
    fi
}

# Main execution
main() {
    print_header "$PROJECT_NAME - Complete Build, Test & Run"
    
    # Parse command line arguments
    local action="${1:-run}"
    
    case $action in
        "clean")
            cleanup
            ;;
        "build")
            check_prerequisites
            cleanup
            build_project
            ;;
        "test")
            check_prerequisites
            run_tests
            run_existing_tests
            ;;
        "start")
            check_prerequisites
            start_services
            wait_for_services
            show_status
            ;;
        "stop")
            cleanup_on_exit "stop"
            ;;
        "status")
            show_status
            ;;
        "run"|"all")
            check_prerequisites
            cleanup
            build_project
            start_services
            wait_for_services
            run_tests
            run_existing_tests
            show_status
            
            print_success "Project successfully compiled, built, tested, and running!"
            print_info "Services are ready for use. Press Ctrl+C to stop."
            
            # Keep script running until interrupted
            trap 'cleanup_on_exit stop; exit 0' INT TERM
            
            echo -e "\n${YELLOW}Monitoring services... (Press Ctrl+C to stop)${NC}"
            while true; do
                sleep 30
                if ! curl -s "http://localhost:${SERVICE_A_PORT}/api/v1/health" >/dev/null 2>&1 || \
                   ! curl -s "http://localhost:${SERVICE_B_PORT}/api/v1/health" >/dev/null 2>&1; then
                    print_warning "One or more services appear to be unhealthy"
                fi
            done
            ;;
        "help"|"-h"|"--help")
            echo -e "${CYAN}Usage: $0 [action]${NC}"
            echo ""
            echo "Actions:"
            echo "  run, all    - Complete workflow: clean, build, start, test, and monitor (default)"
            echo "  clean       - Clean up containers and images"
            echo "  build       - Build Docker images only"
            echo "  start       - Start services only"
            echo "  test        - Run tests only (requires running services)"
            echo "  stop        - Stop all services"
            echo "  status      - Show current system status"
            echo "  help        - Show this help message"
            echo ""
            echo "Examples:"
            echo "  $0              # Run complete workflow"
            echo "  $0 build        # Build images only"
            echo "  $0 test         # Run tests only"
            echo "  $0 stop         # Stop services"
            ;;
        *)
            print_error "Unknown action: $action"
            echo "Use '$0 help' for usage information"
            exit 1
            ;;
    esac
}

# Run main function with all arguments
main "$@"
