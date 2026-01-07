#!/bin/bash

# RejpAI - Start Script (Native Mode)
# Starts all services in background

set -e

BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Create PID directory
mkdir -p .pids

echo "======================================"
echo "  🚀 Starting RejpAI Services"
echo "======================================"
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo -e "${RED}❌ Error: .env file not found${NC}"
    echo "Please run ./install-native.sh first"
    exit 1
fi

# Load environment variables
export $(grep -v '^#' .env | xargs)

# Function to check if port is in use
check_port() {
    lsof -i :$1 > /dev/null 2>&1
}

# Function to start service
start_service() {
    local service_name=$1
    local service_path=$2
    local port=$3
    local pid_file=".pids/${service_name}.pid"

    echo -e "${BLUE}Starting ${service_name} on port ${port}...${NC}"

    # Check if already running
    if [ -f "$pid_file" ] && kill -0 $(cat "$pid_file") 2>/dev/null; then
        echo -e "${YELLOW}  ⚠️  ${service_name} is already running (PID: $(cat $pid_file))${NC}"
        return
    fi

    # Check if port is in use
    if check_port $port; then
        echo -e "${RED}  ❌ Port ${port} is already in use${NC}"
        echo "  Please stop the process using port ${port} or change the port"
        exit 1
    fi

    # Start service
    cd "$service_path"
    source venv/bin/activate

    # Set environment variables for the service
    export SERVICE_PORT=$port
    export FLASK_ENV=development

    # Start with nohup
    nohup python app.py > ../../logs/${service_name}.log 2>&1 &
    echo $! > "../../${pid_file}"

    deactivate
    cd - > /dev/null

    echo -e "${GREEN}  ✓ ${service_name} started (PID: $(cat $pid_file))${NC}"
}

# Start Meta Ads Service
start_service "meta-ads-service" "services/meta-ads-service" "5001"

# Start AI Service
start_service "ai-service" "services/ai-service" "5002"

# Start API Gateway
export META_ADS_SERVICE_URL="http://localhost:5001"
export AI_SERVICE_URL="http://localhost:5002"
export SECRET_KEY="${SECRET_KEY:-dev-secret-key-change-in-production}"
start_service "api-gateway" "services/api-gateway" "5000"

# Start Frontend
echo -e "${BLUE}Starting frontend on port 3000...${NC}"
PID_FILE=".pids/frontend.pid"

if [ -f "$PID_FILE" ] && kill -0 $(cat "$PID_FILE") 2>/dev/null; then
    echo -e "${YELLOW}  ⚠️  Frontend is already running (PID: $(cat $PID_FILE))${NC}"
else
    if check_port 3000; then
        echo -e "${RED}  ❌ Port 3000 is already in use${NC}"
        exit 1
    fi

    cd services/frontend
    export REACT_APP_API_URL="http://localhost:5000"
    nohup npm run dev > ../../logs/frontend.log 2>&1 &
    echo $! > "../../${PID_FILE}"
    cd - > /dev/null
    echo -e "${GREEN}  ✓ Frontend started (PID: $(cat $PID_FILE))${NC}"
fi

echo ""
echo -e "${BLUE}⏳ Waiting for services to initialize (10 seconds)...${NC}"
sleep 10

# Health checks
echo ""
echo -e "${BLUE}🏥 Checking service health...${NC}"

check_health() {
    local service=$1
    local url=$2

    if curl -s "$url" > /dev/null 2>&1; then
        echo -e "${GREEN}  ✓ ${service} is healthy${NC}"
    else
        echo -e "${YELLOW}  ⚠️  ${service} may need more time to start${NC}"
    fi
}

check_health "Meta Ads Service" "http://localhost:5001/health"
check_health "AI Service" "http://localhost:5002/health"
check_health "API Gateway" "http://localhost:5000/health"

# Frontend check (Vite doesn't have health endpoint, just check if port responds)
if check_port 3000; then
    echo -e "${GREEN}  ✓ Frontend is running${NC}"
else
    echo -e "${YELLOW}  ⚠️  Frontend may need more time to start${NC}"
fi

echo ""
echo "======================================"
echo -e "  ${GREEN}✅ RejpAI is Running!${NC}"
echo "======================================"
echo ""
echo -e "${BLUE}Access your application:${NC}"
echo "  🌐 Frontend:        http://localhost:3000"
echo "  🔧 API Gateway:     http://localhost:5000"
echo "  📊 Meta Ads API:    http://localhost:5001"
echo "  🤖 AI Service:      http://localhost:5002"
echo ""
echo -e "${BLUE}View logs:${NC}"
echo "  tail -f logs/meta-ads-service.log"
echo "  tail -f logs/ai-service.log"
echo "  tail -f logs/api-gateway.log"
echo "  tail -f logs/frontend.log"
echo ""
echo -e "${BLUE}Stop services:${NC}"
echo "  ./stop.sh"
echo ""
