"""
RejpAI - AI Service
Služba pro analýzu kampaní pomocí různých AI providerů
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import logging
from datetime import datetime
from ai_providers import OpenAIProvider, GeminiProvider, ClaudeProvider
from optimization_engine import OptimizationEngine

# Konfigurace loggingu
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/ai-service.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Inicializace AI providerů
ai_providers = {
    'openai': OpenAIProvider(api_key=os.getenv('OPENAI_API_KEY')),
    'gemini': GeminiProvider(api_key=os.getenv('GEMINI_API_KEY')),
    'claude': ClaudeProvider(api_key=os.getenv('ANTHROPIC_API_KEY'))
}

# Inicializace optimization engine
optimization_engine = OptimizationEngine()


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'ai-service',
        'timestamp': datetime.utcnow().isoformat(),
        'available_providers': list(ai_providers.keys())
    })


@app.route('/api/analyze', methods=['POST'])
def analyze_campaigns():
    """
    Analýza kampaní pomocí AI
    Body: {
        "provider": "openai|gemini|claude",
        "campaigns": [...],
        "insights": [...],
        "optimization_goals": {
            "target_roas": 4.0,
            "max_cpc": 50,
            "min_conversion_rate": 2.0
        }
    }
    """
    try:
        data = request.json
        provider_name = data.get('provider', 'openai')
        campaigns = data.get('campaigns', [])
        insights = data.get('insights', [])
        optimization_goals = data.get('optimization_goals', {})

        if not campaigns:
            return jsonify({
                'success': False,
                'error': 'Chybí data kampaní'
            }), 400

        # Výběr AI providera
        if provider_name not in ai_providers:
            return jsonify({
                'success': False,
                'error': f'Neznámý AI provider: {provider_name}'
            }), 400

        provider = ai_providers[provider_name]

        logger.info(f"Analýza {len(campaigns)} kampaní pomocí {provider_name}")

        # Analýza pomocí AI
        suggestions = provider.analyze_campaigns(
            campaigns=campaigns,
            insights=insights,
            optimization_goals=optimization_goals
        )

        return jsonify({
            'success': True,
            'provider': provider_name,
            'suggestions': suggestions,
            'timestamp': datetime.utcnow().isoformat()
        })

    except Exception as e:
        logger.error(f"Chyba při analýze: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/optimize/campaign', methods=['POST'])
def optimize_campaign():
    """
    Optimalizace jednotlivé kampaně
    Body: {
        "provider": "openai|gemini|claude",
        "campaign": {...},
        "insights": {...},
        "use_offline_rules": false
    }
    """
    try:
        data = request.json
        provider_name = data.get('provider', 'openai')
        campaign = data.get('campaign', {})
        insights = data.get('insights', {})
        use_offline_rules = data.get('use_offline_rules', False)

        if not campaign:
            return jsonify({
                'success': False,
                'error': 'Chybí data kampaně'
            }), 400

        logger.info(f"Optimalizace kampaně {campaign.get('id')} pomocí {provider_name}")

        # Pokud je offline režim, použij základní pravidla
        if use_offline_rules:
            suggestions = optimization_engine.apply_offline_rules(campaign, insights)
            provider_used = 'offline_rules'
        else:
            provider = ai_providers[provider_name]
            suggestions = provider.optimize_single_campaign(campaign, insights)
            provider_used = provider_name

        return jsonify({
            'success': True,
            'provider': provider_used,
            'campaign_id': campaign.get('id'),
            'suggestions': suggestions,
            'timestamp': datetime.utcnow().isoformat()
        })

    except Exception as e:
        logger.error(f"Chyba při optimalizaci: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/optimize/adset', methods=['POST'])
def optimize_adset():
    """Optimalizace ad setu"""
    try:
        data = request.json
        provider_name = data.get('provider', 'openai')
        adset = data.get('adset', {})
        insights = data.get('insights', {})
        use_offline_rules = data.get('use_offline_rules', False)

        if not adset:
            return jsonify({
                'success': False,
                'error': 'Chybí data ad setu'
            }), 400

        if use_offline_rules:
            suggestions = optimization_engine.apply_offline_rules_adset(adset, insights)
            provider_used = 'offline_rules'
        else:
            provider = ai_providers[provider_name]
            suggestions = provider.optimize_adset(adset, insights)
            provider_used = provider_name

        return jsonify({
            'success': True,
            'provider': provider_used,
            'adset_id': adset.get('id'),
            'suggestions': suggestions
        })

    except Exception as e:
        logger.error(f"Chyba při optimalizaci ad setu: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/compare-providers', methods=['POST'])
def compare_providers():
    """
    Porovnání návrhů od různých AI providerů
    Body: {
        "campaigns": [...],
        "insights": [...]
    }
    """
    try:
        data = request.json
        campaigns = data.get('campaigns', [])
        insights = data.get('insights', [])

        if not campaigns:
            return jsonify({
                'success': False,
                'error': 'Chybí data kampaní'
            }), 400

        logger.info(f"Porovnání providerů pro {len(campaigns)} kampaní")

        # Analýza všemi providery
        results = {}
        for provider_name, provider in ai_providers.items():
            try:
                suggestions = provider.analyze_campaigns(
                    campaigns=campaigns,
                    insights=insights,
                    optimization_goals={}
                )
                results[provider_name] = suggestions
            except Exception as e:
                logger.error(f"Chyba u providera {provider_name}: {str(e)}")
                results[provider_name] = {
                    'error': str(e)
                }

        return jsonify({
            'success': True,
            'results': results,
            'timestamp': datetime.utcnow().isoformat()
        })

    except Exception as e:
        logger.error(f"Chyba při porovnání providerů: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/providers', methods=['GET'])
def get_providers():
    """Získání seznamu dostupných AI providerů a jejich statusu"""
    try:
        providers_status = {}
        for name, provider in ai_providers.items():
            providers_status[name] = {
                'available': provider.is_available(),
                'model': provider.get_model_name()
            }

        return jsonify({
            'success': True,
            'providers': providers_status
        })

    except Exception as e:
        logger.error(f"Chyba při načítání providerů: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('SERVICE_PORT', 5002))
    logger.info(f"Spouštění AI Service na portu {port}")
    app.run(host='0.0.0.0', port=port, debug=True)
