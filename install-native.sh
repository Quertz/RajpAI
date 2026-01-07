#!/bin/bash

# RejpAI - Native Installation Script for macOS (No Docker Required)
# Author: RejpAI Team
# Version: 2.0.0

set -e

BLUE='\033[0;34m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "======================================"
echo "  🎯 RejpAI - Meta Ads Optimizer"
echo "  Native Installation (No Docker)"
echo "======================================"
echo ""

# Check macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo -e "${RED}❌ This script is for macOS only${NC}"
    exit 1
fi

echo -e "${GREEN}✓ macOS detected${NC}"
echo ""

# Function to check if command exists
command_exists() {
    command -v "$1" &> /dev/null
}

# Check/Install Homebrew
echo -e "${BLUE}🔍 Checking Homebrew...${NC}"
if ! command_exists brew; then
    echo -e "${YELLOW}📦 Homebrew not found. Installing...${NC}"
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

    # Add Homebrew to PATH for Apple Silicon
    if [[ $(uname -m) == 'arm64' ]]; then
        echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
        eval "$(/opt/homebrew/bin/brew shellenv)"
    fi
else
    echo -e "${GREEN}✓ Homebrew installed${NC}"
fi
echo ""

# Check/Install Python 3.11
echo -e "${BLUE}🔍 Checking Python 3.11...${NC}"
if ! command_exists python3.11; then
    echo -e "${YELLOW}🐍 Python 3.11 not found. Installing...${NC}"
    brew install python@3.11
else
    echo -e "${GREEN}✓ Python 3.11 installed ($(python3.11 --version))${NC}"
fi
echo ""

# Check/Install Node.js 18
echo -e "${BLUE}🔍 Checking Node.js...${NC}"
if ! command_exists node; then
    echo -e "${YELLOW}📦 Node.js not found. Installing Node.js 18...${NC}"
    brew install node@18
    brew link node@18
else
    NODE_VERSION=$(node --version)
    echo -e "${GREEN}✓ Node.js installed ($NODE_VERSION)${NC}"
fi
echo ""

# Create .env file
echo -e "${BLUE}⚙️  Setting up environment...${NC}"
if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ Created .env file from .env.example${NC}"
    echo ""
    echo -e "${YELLOW}⚠️  IMPORTANT: Edit .env file and add your API keys:${NC}"
    echo "   - META_APP_ID"
    echo "   - META_APP_SECRET"
    echo "   - META_ACCESS_TOKEN"
    echo "   - META_AD_ACCOUNT_ID"
    echo "   - OPENAI_API_KEY (or GEMINI_API_KEY or ANTHROPIC_API_KEY)"
    echo ""
    read -p "Press Enter after editing .env file to continue..."
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi
echo ""

# Create log directories
echo -e "${BLUE}📁 Creating directories...${NC}"
mkdir -p services/meta-ads-service/logs
mkdir -p services/ai-service/logs
mkdir -p services/api-gateway/logs
mkdir -p logs
echo -e "${GREEN}✓ Log directories created${NC}"
echo ""

# Setup Python virtual environments and install dependencies
echo -e "${BLUE}🐍 Setting up Python environments...${NC}"

# Meta Ads Service
echo "  → Setting up meta-ads-service..."
cd services/meta-ads-service
if [ ! -d "venv" ]; then
    python3.11 -m venv venv
fi
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1
deactivate
cd ../..
echo -e "${GREEN}    ✓ meta-ads-service ready${NC}"

# AI Service
echo "  → Setting up ai-service..."
cd services/ai-service
if [ ! -d "venv" ]; then
    python3.11 -m venv venv
fi
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1
deactivate
cd ../..
echo -e "${GREEN}    ✓ ai-service ready${NC}"

# API Gateway
echo "  → Setting up api-gateway..."
cd services/api-gateway
if [ ! -d "venv" ]; then
    python3.11 -m venv venv
fi
source venv/bin/activate
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt > /dev/null 2>&1
deactivate
cd ../..
echo -e "${GREEN}    ✓ api-gateway ready${NC}"

echo ""

# Setup Frontend
echo -e "${BLUE}📦 Setting up Frontend...${NC}"
cd services/frontend
if [ ! -d "node_modules" ]; then
    echo "  → Installing npm dependencies..."
    npm install > /dev/null 2>&1
    echo -e "${GREEN}    ✓ Frontend dependencies installed${NC}"
else
    echo -e "${GREEN}    ✓ Frontend dependencies already installed${NC}"
fi
cd ../..
echo ""

# Create PID directory
mkdir -p .pids

# Installation complete
echo "======================================"
echo -e "  ${GREEN}✅ Installation Complete!${NC}"
echo "======================================"
echo ""
echo -e "${BLUE}To start RejpAI:${NC}"
echo "  ./start.sh"
echo ""
echo -e "${BLUE}To stop RejpAI:${NC}"
echo "  ./stop.sh"
echo ""
echo -e "${BLUE}After starting, access:${NC}"
echo "  🌐 Frontend:  http://localhost:3000"
echo "  🔧 API:       http://localhost:5000"
echo ""
echo "🎉 Thank you for using RejpAI!"
echo ""
