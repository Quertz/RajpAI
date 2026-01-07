"""
RejpAI - Meta Ads Service
Služba pro načítání a správu Meta reklamních kampaní
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import logging
from datetime import datetime
from meta_ads_client import MetaAdsClient

# Konfigurace loggingu
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/meta-ads-service.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Inicializace Meta Ads klienta
meta_client = MetaAdsClient(
    app_id=os.getenv('META_APP_ID'),
    app_secret=os.getenv('META_APP_SECRET'),
    access_token=os.getenv('META_ACCESS_TOKEN')
)


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'meta-ads-service',
        'timestamp': datetime.utcnow().isoformat()
    })


@app.route('/api/accounts', methods=['GET'])
def get_accounts():
    """Získání seznamu reklamních účtů"""
    try:
        accounts = meta_client.get_ad_accounts()
        logger.info(f"Načteno {len(accounts)} reklamních účtů")
        return jsonify({
            'success': True,
            'data': accounts,
            'count': len(accounts)
        })
    except Exception as e:
        logger.error(f"Chyba při načítání účtů: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/campaigns', methods=['GET'])
def get_campaigns():
    """Získání seznamu kampaní s možností filtrace"""
    try:
        account_id = request.args.get('account_id')
        limit = int(request.args.get('limit', 100))
        offset = int(request.args.get('offset', 0))
        status = request.args.get('status', 'ACTIVE')  # ACTIVE, PAUSED, ARCHIVED

        if not account_id:
            return jsonify({
                'success': False,
                'error': 'account_id je povinný parametr'
            }), 400

        campaigns = meta_client.get_campaigns(
            account_id=account_id,
            limit=limit,
            offset=offset,
            status=status
        )

        logger.info(f"Načteno {len(campaigns)} kampaní pro účet {account_id}")
        return jsonify({
            'success': True,
            'data': campaigns,
            'count': len(campaigns),
            'pagination': {
                'limit': limit,
                'offset': offset
            }
        })
    except Exception as e:
        logger.error(f"Chyba při načítání kampaní: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/campaigns/<campaign_id>', methods=['GET'])
def get_campaign_details(campaign_id):
    """Získání detailů jednotlivé kampaně včetně ad sets a ads"""
    try:
        campaign_data = meta_client.get_campaign_with_details(campaign_id)

        logger.info(f"Načteny detaily kampaně {campaign_id}")
        return jsonify({
            'success': True,
            'data': campaign_data
        })
    except Exception as e:
        logger.error(f"Chyba při načítání detailů kampaně {campaign_id}: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/campaigns/<campaign_id>/insights', methods=['GET'])
def get_campaign_insights(campaign_id):
    """Získání statistik a insights pro kampaň"""
    try:
        date_from = request.args.get('date_from')
        date_to = request.args.get('date_to')

        insights = meta_client.get_campaign_insights(
            campaign_id=campaign_id,
            date_from=date_from,
            date_to=date_to
        )

        logger.info(f"Načteny insights pro kampaň {campaign_id}")
        return jsonify({
            'success': True,
            'data': insights
        })
    except Exception as e:
        logger.error(f"Chyba při načítání insights: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/adsets', methods=['GET'])
def get_adsets():
    """Získání ad sets pro kampaň"""
    try:
        campaign_id = request.args.get('campaign_id')
        limit = int(request.args.get('limit', 100))

        if not campaign_id:
            return jsonify({
                'success': False,
                'error': 'campaign_id je povinný parametr'
            }), 400

        adsets = meta_client.get_adsets(campaign_id=campaign_id, limit=limit)

        return jsonify({
            'success': True,
            'data': adsets,
            'count': len(adsets)
        })
    except Exception as e:
        logger.error(f"Chyba při načítání ad sets: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/ads', methods=['GET'])
def get_ads():
    """Získání ads pro ad set"""
    try:
        adset_id = request.args.get('adset_id')
        limit = int(request.args.get('limit', 100))

        if not adset_id:
            return jsonify({
                'success': False,
                'error': 'adset_id je povinný parametr'
            }), 400

        ads = meta_client.get_ads(adset_id=adset_id, limit=limit)

        return jsonify({
            'success': True,
            'data': ads,
            'count': len(ads)
        })
    except Exception as e:
        logger.error(f"Chyba při načítání ads: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/campaigns/<campaign_id>/update', methods=['POST'])
def update_campaign(campaign_id):
    """Aktualizace kampaně (s podporou Dry Run)"""
    try:
        data = request.json
        dry_run = data.get('dry_run', False)
        updates = data.get('updates', {})

        if dry_run:
            # Dry run - pouze validace bez skutečné změny
            result = meta_client.validate_campaign_update(campaign_id, updates)
            logger.info(f"Dry run pro kampaň {campaign_id}")
        else:
            # Skutečná aktualizace
            result = meta_client.update_campaign(campaign_id, updates)
            logger.info(f"Aktualizována kampaň {campaign_id}")

        return jsonify({
            'success': True,
            'data': result,
            'dry_run': dry_run
        })
    except Exception as e:
        logger.error(f"Chyba při aktualizaci kampaně {campaign_id}: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/adsets/<adset_id>/update', methods=['POST'])
def update_adset(adset_id):
    """Aktualizace ad setu (s podporou Dry Run)"""
    try:
        data = request.json
        dry_run = data.get('dry_run', False)
        updates = data.get('updates', {})

        if dry_run:
            result = meta_client.validate_adset_update(adset_id, updates)
            logger.info(f"Dry run pro ad set {adset_id}")
        else:
            result = meta_client.update_adset(adset_id, updates)
            logger.info(f"Aktualizován ad set {adset_id}")

        return jsonify({
            'success': True,
            'data': result,
            'dry_run': dry_run
        })
    except Exception as e:
        logger.error(f"Chyba při aktualizaci ad setu {adset_id}: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/ads/<ad_id>/update', methods=['POST'])
def update_ad(ad_id):
    """Aktualizace ad (s podporou Dry Run)"""
    try:
        data = request.json
        dry_run = data.get('dry_run', False)
        updates = data.get('updates', {})

        if dry_run:
            result = meta_client.validate_ad_update(ad_id, updates)
            logger.info(f"Dry run pro ad {ad_id}")
        else:
            result = meta_client.update_ad(ad_id, updates)
            logger.info(f"Aktualizován ad {ad_id}")

        return jsonify({
            'success': True,
            'data': result,
            'dry_run': dry_run
        })
    except Exception as e:
        logger.error(f"Chyba při aktualizaci ad {ad_id}: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('SERVICE_PORT', 5001))
    logger.info(f"Spouštění Meta Ads Service na portu {port}")
    app.run(host='0.0.0.0', port=port, debug=True)
