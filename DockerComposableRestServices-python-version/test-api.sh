#!/bin/bash

# Test script for Python Docker Composable REST Services
# This script tests the API endpoints to verify functionality

set -e

echo "🧪 Testing Python Docker Composable REST Services..."
echo "=================================================="

# Base URLs
SERVICE_A_URL="http://localhost:8080"
SERVICE_B_URL="http://localhost:8081"

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to test an endpoint
test_endpoint() {
    local method=$1
    local url=$2
    local description=$3
    local expected_status=$4
    
    echo -e "${YELLOW}Testing:${NC} $description"
    echo "  $method $url"
    
    if [ "$method" = "GET" ]; then
        response=$(curl -s -w "HTTPSTATUS:%{http_code}" "$url")
    else
        response=$(curl -s -w "HTTPSTATUS:%{http_code}" -X "$method" "$url")
    fi
    
    http_status=$(echo $response | tr -d '\n' | sed -e 's/.*HTTPSTATUS://')
    body=$(echo $response | sed -e 's/HTTPSTATUS\:.*//g')
    
    if [ "$http_status" -eq "$expected_status" ]; then
        echo -e "  ${GREEN}✅ PASS${NC} (Status: $http_status)"
        echo "  Response: $body"
    else
        echo -e "  ${RED}❌ FAIL${NC} (Expected: $expected_status, Got: $http_status)"
        echo "  Response: $body"
    fi
    echo ""
}

# Wait for services to be ready
echo "⏳ Waiting for services to start..."
sleep 5

# Test Service A Health
test_endpoint "GET" "$SERVICE_A_URL/api/v1/health" "Service A Health Check" 200

# Test Service B Health  
test_endpoint "GET" "$SERVICE_B_URL/api/v1/health" "Service B Health Check" 200

# Test sending a message
echo -e "${YELLOW}Testing:${NC} Send encrypted message"
response=$(curl -s -w "HTTPSTATUS:%{http_code}" -X POST "$SERVICE_A_URL/api/v1/send-message?message=Hello%20Python%20World")
http_status=$(echo $response | tr -d '\n' | sed -e 's/.*HTTPSTATUS://')
body=$(echo $response | sed -e 's/HTTPSTATUS\:.*//g')

if [ "$http_status" -eq 200 ]; then
    echo -e "  ${GREEN}✅ PASS${NC} (Status: $http_status)"
    echo "  Response: $body"
else
    echo -e "  ${RED}❌ FAIL${NC} (Expected: 200, Got: $http_status)"
    echo "  Response: $body"
fi
echo ""

# Test getting last message
test_endpoint "GET" "$SERVICE_B_URL/api/v1/last-message" "Get last message from Service B" 200

# Test broadcast message
echo -e "${YELLOW}Testing:${NC} Send broadcast message"
response=$(curl -s -w "HTTPSTATUS:%{http_code}" -X POST "$SERVICE_A_URL/api/v1/broadcast?message=Emergency%20Alert")
http_status=$(echo $response | tr -d '\n' | sed -e 's/.*HTTPSTATUS://')
body=$(echo $response | sed -e 's/HTTPSTATUS\:.*//g')

if [ "$http_status" -eq 200 ]; then
    echo -e "  ${GREEN}✅ PASS${NC} (Status: $http_status)"
    echo "  Response: $body"
else
    echo -e "  ${RED}❌ FAIL${NC} (Expected: 200, Got: $http_status)"
    echo "  Response: $body"
fi
echo ""

# Test message statistics
test_endpoint "GET" "$SERVICE_B_URL/api/v1/messages/count" "Get message statistics" 200

echo "🎉 Testing completed!"
echo ""
echo "💡 Additional manual tests you can run:"
echo "  • Test with special characters: curl -X POST \"$SERVICE_A_URL/api/v1/send-message?message=Special%20chars%20%40%23%24%25\""
echo "  • Send multiple messages and check counting"
echo "  • View API documentation: $SERVICE_A_URL/docs and $SERVICE_B_URL/docs"
