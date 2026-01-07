#!/bin/bash

# RejpAI - Stop Script (Native Mode)
# Stops all running services

BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo "======================================"
echo "  🛑 Stopping RejpAI Services"
echo "======================================"
echo ""

# Function to stop service
stop_service() {
    local service_name=$1
    local pid_file=".pids/${service_name}.pid"

    if [ -f "$pid_file" ]; then
        local pid=$(cat "$pid_file")
        if kill -0 "$pid" 2>/dev/null; then
            echo -e "${BLUE}Stopping ${service_name} (PID: ${pid})...${NC}"
            kill "$pid" 2>/dev/null || kill -9 "$pid" 2>/dev/null
            rm "$pid_file"
            echo -e "${GREEN}  ✓ ${service_name} stopped${NC}"
        else
            echo -e "${YELLOW}  ⚠️  ${service_name} is not running${NC}"
            rm "$pid_file"
        fi
    else
        echo -e "${YELLOW}  ⚠️  ${service_name} PID file not found (may not be running)${NC}"
    fi
}

# Stop all services
stop_service "meta-ads-service"
stop_service "ai-service"
stop_service "api-gateway"
stop_service "frontend"

# Clean up any orphaned processes
echo ""
echo -e "${BLUE}Checking for orphaned processes...${NC}"

# Kill any remaining Python Flask processes on our ports
for port in 5000 5001 5002; do
    pid=$(lsof -ti :$port 2>/dev/null)
    if [ ! -z "$pid" ]; then
        echo -e "${YELLOW}  Killing orphaned process on port ${port} (PID: ${pid})${NC}"
        kill -9 $pid 2>/dev/null
    fi
done

# Kill any remaining Vite processes on port 3000
pid=$(lsof -ti :3000 2>/dev/null)
if [ ! -z "$pid" ]; then
    echo -e "${YELLOW}  Killing orphaned frontend process on port 3000 (PID: ${pid})${NC}"
    kill -9 $pid 2>/dev/null
fi

echo ""
echo "======================================"
echo -e "  ${GREEN}✅ All services stopped${NC}"
echo "======================================"
echo ""
echo -e "${BLUE}To start services again:${NC}"
echo "  ./start.sh"
echo ""
