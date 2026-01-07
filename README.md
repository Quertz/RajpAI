# 🎯 RejpAI - Meta Ads Campaign Optimizer

> Inteligentní optimalizátor Meta reklamních kampaní s podporou AI (OpenAI, Gemini, Claude)

RejpAI je pokročilý nástroj pro analýzu a optimalizaci Meta (Facebook/Instagram) reklamních kampaní s využitím umělé inteligence. Systém automaticky analyzuje vaše kampaně, identifikuje problémy a navrhuje konkrétní optimalizace zaměřené na maximalizaci ROI.

## ✨ Hlavní funkce

- 🤖 **AI Analýza** - Podpora pro OpenAI GPT-4, Google Gemini a Anthropic Claude
- 📊 **Real-time Monitoring** - Sledování výkonu kampaní v reálném čase
- 🎯 **Inteligentní Doporučení** - Konkrétní návrhy na optimalizaci s očekávaným dopadem
- 🔄 **Dry Run Mode** - Testování změn bez skutečné aplikace
- ⚡ **Virtualizace** - Optimalizované UI pro tisíce kampaní
- 🏗️ **Microservices** - Modulární architektura pro snadnou údržbu a rozšiřování
- 📴 **Offline Režim** - Základní optimalizace i bez připojení k AI službám

## 🏗️ Architektura

Projekt je postaven jako microservices aplikace:

```
RejpAI/
├── services/
│   ├── meta-ads-service/    # Meta Ads API integrace (Python/Flask)
│   ├── ai-service/           # AI analýza (OpenAI, Gemini, Claude)
│   ├── api-gateway/          # API Gateway (Flask)
│   └── frontend/             # React UI s Vite
├── shared/
│   └── basics.txt            # Offline optimalizační pravidla
├── docker-compose.yml
├── install.sh                # Instalační skript pro macOS
└── README.md
```

### Technologie

**Backend:**
- Python 3.11 + Flask
- Meta Marketing API v23.0
- OpenAI API, Google Gemini API, Anthropic Claude API
- Docker & Docker Compose

**Frontend:**
- React 18 + Vite
- TailwindCSS
- TanStack Query (React Query)
- TanStack Virtual (virtualizace)
- Zustand (state management)

## 📋 Požadavky

- macOS (doporučeno) nebo Linux
- Docker Desktop 4.0+
- Docker Compose 2.0+
- 4GB+ RAM
- Meta Business Manager účet
- API klíč alespoň jednoho AI providera (OpenAI/Gemini/Claude)

## 🚀 Rychlá instalace (macOS)

### Metoda 1: Native Installation (Bez Dockeru) - DOPORUČENO

**One-liner instalace přes curl:**

```bash
curl -fsSL https://raw.githubusercontent.com/Quertz/RejpAI/main/install-native.sh | bash
```

Nebo manuálně:

```bash
git clone <repository-url>
cd RejpAI
chmod +x install-native.sh
./install-native.sh
```

Skript automaticky:
- ✅ Zkontroluje a nainstaluje Homebrew
- ✅ Nainstaluje Python 3.11 a Node.js 18
- ✅ Vytvoří virtual environments pro každou službu
- ✅ Nainstaluje všechny závislosti
- ✅ Vytvoří .env soubor z .env.example
- ✅ Vytvoří launch scripty

**Spuštění služeb:**

```bash
./start.sh    # Spustí všechny služby
./stop.sh     # Zastaví všechny služby
```

**Výhody nativní instalace:**
- 🚀 Rychlejší start aplikace
- 💾 Menší spotřeba RAM
- 🔧 Snazší debugging
- ❌ Žádný Docker není potřeba

---

### Metoda 2: Docker Installation (Pro pokročilé)

```bash
git clone <repository-url>
cd RejpAI
chmod +x install.sh
./install.sh
```

Skript automaticky:
- ✅ Zkontroluje a nainstaluje Homebrew
- ✅ Zkontroluje Docker a Docker Compose
- ✅ Nainstaluje Python 3.11 a Node.js 18
- ✅ Vytvoří .env soubor z .env.example
- ✅ Sestaví Docker images
- ✅ Spustí všechny služby
- ✅ Provede health check

### 3. Konfigurace .env

Před spuštěním vyplňte v `.env` souboru:

```env
# Meta Ads API
META_APP_ID=your_meta_app_id_here
META_APP_SECRET=your_meta_app_secret_here
META_ACCESS_TOKEN=your_meta_access_token_here
META_AD_ACCOUNT_ID=act_your_ad_account_id_here

# Alespoň jeden AI provider
OPENAI_API_KEY=sk-your-openai-key-here
# NEBO
GEMINI_API_KEY=your-gemini-api-key-here
# NEBO
ANTHROPIC_API_KEY=sk-ant-your-claude-key-here
```

### 4. Spuštění

Po instalaci bude RejpAI dostupný na:

- **Frontend UI:** http://localhost:3000
- **API Gateway:** http://localhost:5000
- **Meta Ads Service:** http://localhost:5001
- **AI Service:** http://localhost:5002

## 🔐 Nastavení Meta Business Přístupů

### Krok 1: Vytvoření Meta App

1. Přejděte na [Meta Developers](https://developers.facebook.com/apps)
2. Klikněte na **"Create App"**
3. Vyberte typ **"Business"**
4. Vyplňte:
   - App Name: např. "RejpAI Optimizer"
   - Contact Email: váš email
   - Business Account: vyberte váš business account

### Krok 2: Přidání Marketing API

1. V levém menu klikněte na **"Add Product"**
2. Najděte **"Marketing API"** a klikněte **"Set Up"**
3. Postupujte podle kroků verifikace

### Krok 3: Získání App ID a App Secret

1. V levém menu klikněte na **"Settings"** → **"Basic"**
2. Zkopírujte:
   - **App ID** → do `META_APP_ID`
   - **App Secret** (klikněte "Show") → do `META_APP_SECRET`

### Krok 4: Vygenerování Access Token

1. Přejděte na **"Tools"** → **"Access Token Tool"**
2. Nebo použijte [Graph API Explorer](https://developers.facebook.com/tools/explorer/)
3. Vyberte vaši aplikaci
4. Klikněte **"Generate Access Token"**
5. Vyberte oprávnění:
   - `ads_read` - čtení reklamních dat
   - `ads_management` - správa reklam
   - `business_management` - správa business účtu
6. Zkopírujte token → do `META_ACCESS_TOKEN`

**⚠️ DŮLEŽITÉ:** Pro produkční použití vyměňte short-lived token za long-lived:

```bash
curl -G \
  -d "grant_type=fb_exchange_token" \
  -d "client_id=YOUR_APP_ID" \
  -d "client_secret=YOUR_APP_SECRET" \
  -d "fb_exchange_token=YOUR_SHORT_LIVED_TOKEN" \
  https://graph.facebook.com/v23.0/oauth/access_token
```

### Krok 5: Získání Ad Account ID

1. Přejděte do [Meta Ads Manageru](https://business.facebook.com/adsmanager)
2. V levém horním rohu klikněte na název účtu
3. V URL adrese najdete ID ve formátu: `act_123456789`
4. Zkopírujte celé ID včetně `act_` → do `META_AD_ACCOUNT_ID`

## 📖 Použití

### 1. První spuštění

1. Otevřete http://localhost:3000
2. Přejděte do **Nastavení**
3. Vyplňte **Ad Account ID** (např. `act_123456789`)
4. Vyberte preferovaný **AI Provider**
5. Klikněte **Uložit nastavení**

### 2. Načtení kampaní

1. Přejděte do sekce **Kampaně**
2. Klikněte **Obnovit** pro načtení kampaní z Meta
3. Prohlédněte si seznam kampaní
4. Použijte filtry pro zobrazení pouze aktivních/pozastavených kampaní

### 3. AI Analýza

1. Přejděte do sekce **Analýza**
2. Vyberte AI providera (OpenAI/Gemini/Claude)
3. Klikněte **Spustit analýzu**
4. Počkejte na dokončení (obvykle 30-60s)
5. Prohlédněte si návrhy optimalizací

### 4. Aplikace změn

1. V sekci Analýza zaškrtněte návrhy, které chcete aplikovat
2. **Dry Run režim** (doporučeno):
   - Zapnutý = pouze simulace, žádné skutečné změny
   - Vypnutý = skutečná aplikace změn
3. Klikněte **Aplikovat vybrané**
4. Zkontrolujte výsledky

## 🎯 Optimalizační Metriky pro 2026

RejpAI používá následující benchmarky pro e-commerce kampaně:

| Metrika | Ideální hodnota | Minimální | Kritická |
|---------|----------------|-----------|----------|
| **ROAS** (Meta Ads) | 4.0+ | 2.5 | < 2.0 |
| **Conversion Rate** | 2.0%+ | 1.0% | < 0.5% |
| **CPC** | 20-30 Kč | < 50 Kč | > 100 Kč |
| **CPM** | 50-70 Kč | < 100 Kč | > 200 Kč |
| **CTR** | 2.5%+ | 1.5% | < 0.8% |
| **Frequency** | 1.5-2.5 | < 3.0 | > 5.0 |

*Zdroje: Meta Ads benchmarky 2026, WebFX, FirstPageSage*

## 🛠️ Správa služeb

### Native Mode (Bez Dockeru)

#### Spuštění služeb

```bash
./start.sh
```

#### Zastavení služeb

```bash
./stop.sh
```

#### Sledování logů

```bash
# Všechny logy najednou
tail -f logs/*.log

# Konkrétní služba
tail -f logs/meta-ads-service.log
tail -f logs/ai-service.log
tail -f logs/api-gateway.log
tail -f logs/frontend.log
```

#### Restart služby

```bash
./stop.sh && ./start.sh
```

#### Kontrola běžících procesů

```bash
# Zobrazit PID soubory
cat .pids/*.pid

# Kontrola portů
lsof -i :3000  # Frontend
lsof -i :5000  # API Gateway
lsof -i :5001  # Meta Ads Service
lsof -i :5002  # AI Service
```

---

### Docker Mode (Pro pokročilé)

#### Zobrazení běžících služeb

```bash
docker-compose ps
```

#### Sledování logů

```bash
# Všechny služby
docker-compose logs -f

# Konkrétní služba
docker-compose logs -f frontend
docker-compose logs -f api-gateway
docker-compose logs -f meta-ads-service
docker-compose logs -f ai-service
```

#### Restart služeb

```bash
# Všechny služby
docker-compose restart

# Konkrétní služba
docker-compose restart api-gateway
```

#### Zastavení

```bash
# Zastavit služby (data zůstanou)
docker-compose stop

# Zastavit a odstranit kontejnery
docker-compose down

# Zastavit a odstranit vše včetně volumes
docker-compose down -v
```

#### Rebuild po změnách

```bash
# Rebuild všech služeb
docker-compose build

# Rebuild konkrétní služby
docker-compose build frontend

# Rebuild a restart
docker-compose up -d --build
```

## 🔧 Vývoj

### Lokální vývoj bez Dockeru

**Backend (API Gateway):**

```bash
cd services/api-gateway
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Frontend:**

```bash
cd services/frontend
npm install
npm run dev
```

### Struktura projektu

```
services/
├── meta-ads-service/
│   ├── app.py                 # Flask aplikace
│   ├── meta_ads_client.py     # Meta API klient
│   ├── requirements.txt
│   └── Dockerfile
├── ai-service/
│   ├── app.py                 # Flask aplikace
│   ├── ai_providers.py        # OpenAI, Gemini, Claude
│   ├── optimization_engine.py # Offline pravidla
│   ├── requirements.txt
│   └── Dockerfile
├── api-gateway/
│   ├── app.py                 # Hlavní API Gateway
│   ├── requirements.txt
│   └── Dockerfile
└── frontend/
    ├── src/
    │   ├── components/        # React komponenty
    │   ├── pages/             # Stránky
    │   ├── lib/               # API klient
    │   └── store/             # Zustand store
    ├── package.json
    └── Dockerfile
```

## 🔒 Bezpečnost

### Production checklist

- [ ] Změňte `SECRET_KEY` v `.env`
- [ ] Použijte long-lived access token pro Meta API
- [ ] Nastavte rate limiting
- [ ] Používejte HTTPS
- [ ] Pravidelně rotujte API klíče
- [ ] Monitorujte logy pro podezřelou aktivitu
- [ ] Zálohujte konfiguraci

### Ochrana API klíčů

- ❌ **NIKDY** necommitujte `.env` do gitu
- ✅ Používejte `.env.example` jako template
- ✅ Ukládejte klíče v environment variables nebo secrets manageru
- ✅ Omezte přístup k produkčním klíčům

## 🐛 Řešení problémů

### "Meta Ads Service neodpovídá"

1. Zkontrolujte `.env` - jsou vyplněny všechny Meta credentials?
2. Zkontrolujte logy: `docker-compose logs meta-ads-service`
3. Ověřte platnost access tokenu
4. Zkontrolujte oprávnění tokenu (ads_read, ads_management)

### "AI Service error"

1. Zkontrolujte API klíč vybraného providera v `.env`
2. Ověřte kredit/quota na AI účtu
3. Zkontrolujte logy: `docker-compose logs ai-service`
4. Zkuste přepnout na jiného AI providera

### "Frontend se nenačte"

1. Zkontrolujte, zda běží: `docker-compose ps`
2. Ověřte logy: `docker-compose logs frontend`
3. Zkuste rebuild: `docker-compose build frontend && docker-compose up -d`
4. Zkontrolujte port 3000: `lsof -i :3000`

### "Permission denied" při install.sh

```bash
chmod +x install.sh
```

## 📚 API Dokumentace

### Meta Ads Service (port 5001)

- `GET /health` - Health check
- `GET /api/accounts` - Seznam reklamních účtů
- `GET /api/campaigns` - Seznam kampaní
- `GET /api/campaigns/:id` - Detail kampaně s ad sets a ads
- `GET /api/campaigns/:id/insights` - Statistiky kampaně
- `POST /api/campaigns/:id/update` - Aktualizace kampaně

### AI Service (port 5002)

- `GET /health` - Health check
- `GET /api/providers` - Dostupní AI provideři
- `POST /api/analyze` - Analýza kampaní
- `POST /api/optimize/campaign` - Optimalizace kampaně
- `POST /api/optimize/adset` - Optimalizace ad setu

### API Gateway (port 5000)

- `GET /health` - Health check celého systému
- `POST /api/workflow/full-analysis` - Kompletní workflow
- `POST /api/workflow/apply-suggestions` - Aplikace návrhů
- Všechny Meta Ads a AI endpoints (proxy)

## 🚀 Budoucí rozšíření

Připraveno pro:

- 📊 **Pokročilé reporty** - Exporty, dashboardy, grafy
- 🔔 **Notifikace** - Email/Slack alerts při kritických změnách
- 🤖 **Auto-piloting** - Automatické aplikování schválených optimalizací
- 📈 **A/B Testing** - Systematické testování kreativ a targetingu
- 🌍 **Multi-account** - Správa více Meta účtů najednou
- 💾 **Databáze** - PostgreSQL pro historii optimalizací
- 📱 **Mobile App** - React Native aplikace
- 🔍 **Competitor Analysis** - Analýza konkurence pomocí Meta Ad Library

## 📄 Licence

MIT License - viz LICENSE soubor

## 👥 Autoři

RejpAI Team - Meta Ads Optimization Specialists

## 🤝 Příspěvky

Contributions jsou vítány! Prosím otevřete issue nebo pull request.

## 📞 Podpora

- GitHub Issues: [Otevřít issue](issues)
- Dokumentace: Tento README
- Kontakt: [vaš-email]

---

**Poznámka:** RejpAI je nezávislý nástroj a není oficiálně spojen s Meta Platforms, Inc., OpenAI, Google nebo Anthropic.

## 🎉 Poděkování

Děkujeme za použití RejpAI!

**Zdroje metrik a benchmarků:**
- [Meta Ads API Documentation](https://developers.facebook.com/docs/marketing-api)
- [WebFX E-commerce Benchmarks 2026](https://www.webfx.com/blog/marketing/ecommerce-marketing-benchmarks/)
- [FirstPageSage ROAS Statistics](https://firstpagesage.com/reports/roas-statistics/)
- [Skailama Conversion Rate Benchmarks](https://www.skailama.com/blog/ecommerce-conversion-rate-by-industry)
