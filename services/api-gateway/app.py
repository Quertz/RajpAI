"""
RejpAI - API Gateway
Hlavní Flask aplikace koordinující všechny služby
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import logging
import requests
from datetime import datetime
from functools import wraps

# Konfigurace loggingu
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/api-gateway.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Konfigurace
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
META_ADS_SERVICE_URL = os.getenv('META_ADS_SERVICE_URL', 'http://localhost:5001')
AI_SERVICE_URL = os.getenv('AI_SERVICE_URL', 'http://localhost:5002')


# Dekorátor pro error handling
def handle_errors(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        try:
            return f(*args, **kwargs)
        except requests.RequestException as e:
            logger.error(f"Service communication error: {str(e)}")
            return jsonify({
                'success': False,
                'error': 'Chyba komunikace se službou',
                'details': str(e)
            }), 503
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return jsonify({
                'success': False,
                'error': 'Neočekávaná chyba',
                'details': str(e)
            }), 500
    return decorated_function


@app.route('/health', methods=['GET'])
def health_check():
    """Health check pro celý systém"""
    services_status = {}

    # Kontrola Meta Ads Service
    try:
        response = requests.get(f'{META_ADS_SERVICE_URL}/health', timeout=5)
        services_status['meta_ads'] = {
            'status': 'healthy' if response.status_code == 200 else 'unhealthy',
            'response_time': response.elapsed.total_seconds()
        }
    except Exception as e:
        services_status['meta_ads'] = {
            'status': 'unavailable',
            'error': str(e)
        }

    # Kontrola AI Service
    try:
        response = requests.get(f'{AI_SERVICE_URL}/health', timeout=5)
        services_status['ai_service'] = {
            'status': 'healthy' if response.status_code == 200 else 'unhealthy',
            'response_time': response.elapsed.total_seconds()
        }
    except Exception as e:
        services_status['ai_service'] = {
            'status': 'unavailable',
            'error': str(e)
        }

    overall_status = 'healthy' if all(
        s.get('status') == 'healthy' for s in services_status.values()
    ) else 'degraded'

    return jsonify({
        'status': overall_status,
        'service': 'api-gateway',
        'timestamp': datetime.utcnow().isoformat(),
        'services': services_status
    })


# ============== Meta Ads Endpoints ==============

@app.route('/api/accounts', methods=['GET'])
@handle_errors
def get_accounts():
    """Proxy pro získání reklamních účtů"""
    response = requests.get(f'{META_ADS_SERVICE_URL}/api/accounts')
    return jsonify(response.json()), response.status_code


@app.route('/api/campaigns', methods=['GET'])
@handle_errors
def get_campaigns():
    """Proxy pro získání kampaní"""
    params = request.args.to_dict()
    response = requests.get(f'{META_ADS_SERVICE_URL}/api/campaigns', params=params)
    return jsonify(response.json()), response.status_code


@app.route('/api/campaigns/<campaign_id>', methods=['GET'])
@handle_errors
def get_campaign_details(campaign_id):
    """Proxy pro detaily kampaně"""
    response = requests.get(f'{META_ADS_SERVICE_URL}/api/campaigns/{campaign_id}')
    return jsonify(response.json()), response.status_code


@app.route('/api/campaigns/<campaign_id>/insights', methods=['GET'])
@handle_errors
def get_campaign_insights(campaign_id):
    """Proxy pro insights kampaně"""
    params = request.args.to_dict()
    response = requests.get(
        f'{META_ADS_SERVICE_URL}/api/campaigns/{campaign_id}/insights',
        params=params
    )
    return jsonify(response.json()), response.status_code


# ============== AI Analysis Endpoints ==============

@app.route('/api/analyze', methods=['POST'])
@handle_errors
def analyze_campaigns():
    """Analýza kampaní pomocí AI"""
    data = request.json
    response = requests.post(f'{AI_SERVICE_URL}/api/analyze', json=data)
    return jsonify(response.json()), response.status_code


@app.route('/api/optimize/campaign', methods=['POST'])
@handle_errors
def optimize_campaign():
    """Optimalizace kampaně"""
    data = request.json
    response = requests.post(f'{AI_SERVICE_URL}/api/optimize/campaign', json=data)
    return jsonify(response.json()), response.status_code


@app.route('/api/optimize/adset', methods=['POST'])
@handle_errors
def optimize_adset():
    """Optimalizace ad setu"""
    data = request.json
    response = requests.post(f'{AI_SERVICE_URL}/api/optimize/adset', json=data)
    return jsonify(response.json()), response.status_code


@app.route('/api/providers', methods=['GET'])
@handle_errors
def get_ai_providers():
    """Seznam dostupných AI providerů"""
    response = requests.get(f'{AI_SERVICE_URL}/api/providers')
    return jsonify(response.json()), response.status_code


# ============== Complete Workflow Endpoints ==============

@app.route('/api/workflow/full-analysis', methods=['POST'])
@handle_errors
def full_analysis_workflow():
    """
    Kompletní workflow: načtení kampaní + insights + AI analýza
    Body: {
        "account_id": "act_xxx",
        "provider": "openai|gemini|claude",
        "optimization_goals": {...}
    }
    """
    data = request.json
    account_id = data.get('account_id')
    provider = data.get('provider', 'openai')
    optimization_goals = data.get('optimization_goals', {})

    if not account_id:
        return jsonify({
            'success': False,
            'error': 'account_id je povinný'
        }), 400

    logger.info(f"Spouštím full analysis workflow pro účet {account_id}")

    # 1. Načtení kampaní
    campaigns_response = requests.get(
        f'{META_ADS_SERVICE_URL}/api/campaigns',
        params={'account_id': account_id, 'limit': 50}
    )
    campaigns_data = campaigns_response.json()

    if not campaigns_data.get('success'):
        return jsonify(campaigns_data), campaigns_response.status_code

    campaigns = campaigns_data.get('data', [])
    logger.info(f"Načteno {len(campaigns)} kampaní")

    # 2. Načtení insights pro každou kampaň
    campaigns_with_insights = []
    for campaign in campaigns[:10]:  # Limit pro demo
        try:
            insights_response = requests.get(
                f'{META_ADS_SERVICE_URL}/api/campaigns/{campaign["id"]}/insights'
            )
            insights_data = insights_response.json()

            campaign['insights'] = insights_data.get('data', [])
            campaigns_with_insights.append(campaign)
        except Exception as e:
            logger.error(f"Chyba při načítání insights pro {campaign['id']}: {str(e)}")
            campaign['insights'] = []
            campaigns_with_insights.append(campaign)

    # 3. AI Analýza
    analysis_response = requests.post(
        f'{AI_SERVICE_URL}/api/analyze',
        json={
            'provider': provider,
            'campaigns': campaigns_with_insights,
            'insights': [c.get('insights', []) for c in campaigns_with_insights],
            'optimization_goals': optimization_goals
        }
    )
    analysis_data = analysis_response.json()

    return jsonify({
        'success': True,
        'workflow': 'full_analysis',
        'campaigns_count': len(campaigns_with_insights),
        'provider': provider,
        'analysis': analysis_data.get('suggestions', {}),
        'timestamp': datetime.utcnow().isoformat()
    })


@app.route('/api/workflow/apply-suggestions', methods=['POST'])
@handle_errors
def apply_suggestions_workflow():
    """
    Aplikace AI návrhů na kampaně (s podporou Dry Run)
    Body: {
        "suggestions": [...],
        "dry_run": true/false
    }
    """
    data = request.json
    suggestions = data.get('suggestions', [])
    dry_run = data.get('dry_run', True)

    if not suggestions:
        return jsonify({
            'success': False,
            'error': 'Žádné návrhy k aplikaci'
        }), 400

    logger.info(f"Aplikuji {len(suggestions)} návrhů (dry_run={dry_run})")

    results = []
    for suggestion in suggestions:
        try:
            campaign_id = suggestion.get('campaign_id')
            action = suggestion.get('action', {})

            if not campaign_id or not action:
                continue

            # Volání Meta Ads Service pro update
            update_response = requests.post(
                f'{META_ADS_SERVICE_URL}/api/campaigns/{campaign_id}/update',
                json={
                    'dry_run': dry_run,
                    'updates': {
                        action['field']: action['proposed_value']
                    }
                }
            )

            results.append({
                'campaign_id': campaign_id,
                'success': update_response.status_code == 200,
                'result': update_response.json()
            })

        except Exception as e:
            logger.error(f"Chyba při aplikaci návrhu: {str(e)}")
            results.append({
                'campaign_id': campaign_id,
                'success': False,
                'error': str(e)
            })

    return jsonify({
        'success': True,
        'dry_run': dry_run,
        'applied_count': len(results),
        'results': results
    })


# ============== Statistics Endpoints ==============

@app.route('/api/stats/overview', methods=['GET'])
@handle_errors
def get_stats_overview():
    """Přehledové statistiky účtu"""
    account_id = request.args.get('account_id')

    if not account_id:
        return jsonify({
            'success': False,
            'error': 'account_id je povinný'
        }), 400

    # Načtení kampaní
    campaigns_response = requests.get(
        f'{META_ADS_SERVICE_URL}/api/campaigns',
        params={'account_id': account_id}
    )
    campaigns_data = campaigns_response.json()
    campaigns = campaigns_data.get('data', [])

    # Agregace statistik
    total_campaigns = len(campaigns)
    active_campaigns = len([c for c in campaigns if c.get('effective_status') == 'ACTIVE'])
    total_budget = sum(float(c.get('daily_budget', 0)) for c in campaigns)

    return jsonify({
        'success': True,
        'stats': {
            'total_campaigns': total_campaigns,
            'active_campaigns': active_campaigns,
            'paused_campaigns': total_campaigns - active_campaigns,
            'total_daily_budget': total_budget
        }
    })


if __name__ == '__main__':
    port = int(os.getenv('SERVICE_PORT', 5000))
    logger.info(f"Spouštění API Gateway na portu {port}")
    logger.info(f"Meta Ads Service: {META_ADS_SERVICE_URL}")
    logger.info(f"AI Service: {AI_SERVICE_URL}")
    app.run(host='0.0.0.0', port=port, debug=True)
