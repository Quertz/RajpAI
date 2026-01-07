#!/bin/bash

# RejpAI - Instalační skript pro macOS
# Autor: RejpAI Team
# Verze: 1.0.0

set -e

echo "======================================"
echo "  RejpAI - Meta Ads Optimizer"
echo "  Instalační skript pro macOS"
echo "======================================"
echo ""

# Kontrola macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ Tento skript je určen pouze pro macOS"
    exit 1
fi

echo "✓ Detekován macOS"
echo ""

# Kontrola Homebrew
echo "🔍 Kontroluji Homebrew..."
if ! command -v brew &> /dev/null; then
    echo "📦 Homebrew není nainstalován. Instaluji..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
else
    echo "✓ Homebrew je nainstalován"
fi
echo ""

# Kontrola Docker
echo "🔍 Kontroluji Docker..."
if ! command -v docker &> /dev/null; then
    echo "🐳 Docker není nainstalován."
    echo "Prosím nainstalujte Docker Desktop z: https://www.docker.com/products/docker-desktop"
    echo "Po instalaci spusťte tento skript znovu."
    exit 1
else
    echo "✓ Docker je nainstalován"
fi

# Kontrola Docker Compose
echo "🔍 Kontroluji Docker Compose..."
if ! command -v docker-compose &> /dev/null; then
    echo "📦 Docker Compose není nainstalován. Instaluji..."
    brew install docker-compose
else
    echo "✓ Docker Compose je nainstalován"
fi
echo ""

# Kontrola Python
echo "🔍 Kontroluji Python..."
if ! command -v python3 &> /dev/null; then
    echo "🐍 Python 3 není nainstalován. Instaluji..."
    brew install python@3.11
else
    echo "✓ Python 3 je nainstalován ($(python3 --version))"
fi
echo ""

# Kontrola Node.js
echo "🔍 Kontroluji Node.js..."
if ! command -v node &> /dev/null; then
    echo "📦 Node.js není nainstalován. Instaluji..."
    brew install node@18
else
    echo "✓ Node.js je nainstalován ($(node --version))"
fi
echo ""

# Vytvoření .env souboru
echo "⚙️  Konfigurace prostředí..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✓ Vytvořen .env soubor z .env.example"
    echo ""
    echo "⚠️  DŮLEŽITÉ: Upravte soubor .env a vyplňte své API klíče:"
    echo "   - META_APP_ID"
    echo "   - META_APP_SECRET"
    echo "   - META_ACCESS_TOKEN"
    echo "   - META_AD_ACCOUNT_ID"
    echo "   - OPENAI_API_KEY (nebo GEMINI_API_KEY nebo ANTHROPIC_API_KEY)"
    echo ""
    read -p "Stiskněte Enter pro pokračování po úpravě .env..."
else
    echo "✓ .env soubor již existuje"
fi
echo ""

# Vytvoření složek pro logy
echo "📁 Vytváření složek..."
mkdir -p services/meta-ads-service/logs
mkdir -p services/ai-service/logs
mkdir -p services/api-gateway/logs
echo "✓ Složky pro logy vytvořeny"
echo ""

# Build Docker images
echo "🐳 Sestavuji Docker images..."
docker-compose build
echo "✓ Docker images sestaveny"
echo ""

# Spuštění služeb
echo "🚀 Spouštím RejpAI služby..."
docker-compose up -d
echo "✓ Služby spuštěny"
echo ""

# Čekání na spuštění služeb
echo "⏳ Čekám na inicializaci služeb (30s)..."
sleep 30

# Health check
echo "🏥 Kontrola zdraví služeb..."
if curl -s http://localhost:5000/health > /dev/null; then
    echo "✓ API Gateway je v pořádku"
else
    echo "⚠️  API Gateway neodpovídá (může trvat déle, než se inicializuje)"
fi

if curl -s http://localhost:5001/health > /dev/null; then
    echo "✓ Meta Ads Service je v pořádku"
else
    echo "⚠️  Meta Ads Service neodpovídá"
fi

if curl -s http://localhost:5002/health > /dev/null; then
    echo "✓ AI Service je v pořádku"
else
    echo "⚠️  AI Service neodpovídá"
fi
echo ""

# Informace o dokončení
echo "======================================"
echo "  ✅ Instalace dokončena!"
echo "======================================"
echo ""
echo "RejpAI je nyní spuštěn na:"
echo "  🌐 Frontend:  http://localhost:3000"
echo "  🔧 API:       http://localhost:5000"
echo ""
echo "Užitečné příkazy:"
echo "  docker-compose ps              - Zobrazit běžící služby"
echo "  docker-compose logs -f         - Sledovat logy všech služeb"
echo "  docker-compose logs -f frontend - Sledovat logy frontendu"
echo "  docker-compose stop            - Zastavit služby"
echo "  docker-compose restart         - Restartovat služby"
echo "  docker-compose down            - Zastavit a odstranit kontejnery"
echo ""
echo "Pro více informací viz README.md"
echo ""
echo "🎉 Děkujeme za použití RejpAI!"
echo ""
