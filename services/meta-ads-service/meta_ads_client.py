"""
Meta Ads API Client
Klient pro komunikaci s Meta Marketing API v23.0
"""

from facebook_business.api import FacebookAdsApi
from facebook_business.adobjects.adaccount import AdAccount
from facebook_business.adobjects.campaign import Campaign
from facebook_business.adobjects.adset import AdSet
from facebook_business.adobjects.ad import Ad
from facebook_business.adobjects.adsinsights import AdsInsights
import logging

logger = logging.getLogger(__name__)


class MetaAdsClient:
    """Klient pro Meta Ads API s podporou všech operací"""

    def __init__(self, app_id, app_secret, access_token):
        """Inicializace API klienta"""
        self.app_id = app_id
        self.app_secret = app_secret
        self.access_token = access_token

        # Inicializace Facebook Ads API
        FacebookAdsApi.init(
            app_id=app_id,
            app_secret=app_secret,
            access_token=access_token
        )

        logger.info("Meta Ads API klient inicializován")

    def get_ad_accounts(self):
        """Získání seznamu reklamních účtů"""
        try:
            from facebook_business.adobjects.user import User
            me = User(fbid='me')
            accounts = me.get_ad_accounts(fields=[
                AdAccount.Field.id,
                AdAccount.Field.name,
                AdAccount.Field.account_status,
                AdAccount.Field.currency,
                AdAccount.Field.timezone_name,
                AdAccount.Field.amount_spent,
                AdAccount.Field.balance
            ])

            return [self._format_account(account) for account in accounts]
        except Exception as e:
            logger.error(f"Chyba při načítání účtů: {str(e)}")
            raise

    def get_campaigns(self, account_id, limit=100, offset=0, status='ACTIVE'):
        """Získání kampaní pro účet"""
        try:
            account = AdAccount(account_id)

            # Parametry pro filtrování
            params = {
                'limit': limit,
                'offset': offset
            }

            if status:
                params['effective_status'] = [status]

            campaigns = account.get_campaigns(
                fields=[
                    Campaign.Field.id,
                    Campaign.Field.name,
                    Campaign.Field.status,
                    Campaign.Field.effective_status,
                    Campaign.Field.objective,
                    Campaign.Field.daily_budget,
                    Campaign.Field.lifetime_budget,
                    Campaign.Field.created_time,
                    Campaign.Field.updated_time,
                    Campaign.Field.start_time,
                    Campaign.Field.stop_time
                ],
                params=params
            )

            return [self._format_campaign(campaign) for campaign in campaigns]
        except Exception as e:
            logger.error(f"Chyba při načítání kampaní: {str(e)}")
            raise

    def get_campaign_with_details(self, campaign_id):
        """Získání kompletních detailů kampaně včetně ad sets a ads"""
        try:
            campaign = Campaign(campaign_id)
            campaign_data = campaign.api_get(fields=[
                Campaign.Field.id,
                Campaign.Field.name,
                Campaign.Field.status,
                Campaign.Field.effective_status,
                Campaign.Field.objective,
                Campaign.Field.daily_budget,
                Campaign.Field.lifetime_budget,
                Campaign.Field.created_time,
                Campaign.Field.updated_time
            ])

            # Získání ad sets
            adsets = campaign.get_ad_sets(fields=[
                AdSet.Field.id,
                AdSet.Field.name,
                AdSet.Field.status,
                AdSet.Field.effective_status,
                AdSet.Field.daily_budget,
                AdSet.Field.lifetime_budget,
                AdSet.Field.bid_amount,
                AdSet.Field.targeting,
                AdSet.Field.optimization_goal,
                AdSet.Field.billing_event
            ])

            formatted_adsets = []
            for adset in adsets:
                adset_dict = self._format_adset(adset)

                # Získání ads pro každý ad set
                ads = AdSet(adset['id']).get_ads(fields=[
                    Ad.Field.id,
                    Ad.Field.name,
                    Ad.Field.status,
                    Ad.Field.effective_status,
                    Ad.Field.creative,
                    Ad.Field.created_time,
                    Ad.Field.updated_time
                ])

                adset_dict['ads'] = [self._format_ad(ad) for ad in ads]
                formatted_adsets.append(adset_dict)

            result = self._format_campaign(campaign_data)
            result['adsets'] = formatted_adsets

            return result
        except Exception as e:
            logger.error(f"Chyba při načítání detailů kampaně: {str(e)}")
            raise

    def get_campaign_insights(self, campaign_id, date_from=None, date_to=None):
        """Získání insights (statistik) pro kampaň"""
        try:
            campaign = Campaign(campaign_id)

            params = {
                'level': 'campaign',
                'time_range': {}
            }

            if date_from:
                params['time_range']['since'] = date_from
            if date_to:
                params['time_range']['until'] = date_to

            insights = campaign.get_insights(
                fields=[
                    AdsInsights.Field.impressions,
                    AdsInsights.Field.clicks,
                    AdsInsights.Field.spend,
                    AdsInsights.Field.reach,
                    AdsInsights.Field.frequency,
                    AdsInsights.Field.cpc,
                    AdsInsights.Field.cpm,
                    AdsInsights.Field.cpp,
                    AdsInsights.Field.ctr,
                    AdsInsights.Field.actions,
                    AdsInsights.Field.cost_per_action_type,
                    AdsInsights.Field.purchase_roas,
                    'cost_per_conversion'
                ],
                params=params
            )

            return [self._format_insights(insight) for insight in insights]
        except Exception as e:
            logger.error(f"Chyba při načítání insights: {str(e)}")
            raise

    def get_adsets(self, campaign_id, limit=100):
        """Získání ad sets pro kampaň"""
        try:
            campaign = Campaign(campaign_id)
            adsets = campaign.get_ad_sets(
                fields=[
                    AdSet.Field.id,
                    AdSet.Field.name,
                    AdSet.Field.status,
                    AdSet.Field.effective_status,
                    AdSet.Field.daily_budget,
                    AdSet.Field.lifetime_budget,
                    AdSet.Field.targeting,
                    AdSet.Field.optimization_goal
                ],
                params={'limit': limit}
            )

            return [self._format_adset(adset) for adset in adsets]
        except Exception as e:
            logger.error(f"Chyba při načítání ad sets: {str(e)}")
            raise

    def get_ads(self, adset_id, limit=100):
        """Získání ads pro ad set"""
        try:
            adset = AdSet(adset_id)
            ads = adset.get_ads(
                fields=[
                    Ad.Field.id,
                    Ad.Field.name,
                    Ad.Field.status,
                    Ad.Field.effective_status,
                    Ad.Field.creative,
                    Ad.Field.created_time
                ],
                params={'limit': limit}
            )

            return [self._format_ad(ad) for ad in ads]
        except Exception as e:
            logger.error(f"Chyba při načítání ads: {str(e)}")
            raise

    def update_campaign(self, campaign_id, updates):
        """Aktualizace kampaně"""
        try:
            campaign = Campaign(campaign_id)
            result = campaign.api_update(params=updates)
            logger.info(f"Kampaň {campaign_id} aktualizována")
            return self._format_campaign(result)
        except Exception as e:
            logger.error(f"Chyba při aktualizaci kampaně: {str(e)}")
            raise

    def validate_campaign_update(self, campaign_id, updates):
        """Validace aktualizace kampaně (Dry Run)"""
        try:
            # Načtení aktuálního stavu
            campaign = Campaign(campaign_id)
            current = campaign.api_get()

            # Simulace změn
            simulated = self._format_campaign(current)
            simulated['proposed_changes'] = updates
            simulated['validation'] = {
                'valid': True,
                'warnings': [],
                'errors': []
            }

            # Základní validace
            if 'daily_budget' in updates and int(updates['daily_budget']) < 100:
                simulated['validation']['warnings'].append(
                    'Denní budget je nižší než doporučených 100 Kč'
                )

            return simulated
        except Exception as e:
            logger.error(f"Chyba při validaci: {str(e)}")
            raise

    def update_adset(self, adset_id, updates):
        """Aktualizace ad setu"""
        try:
            adset = AdSet(adset_id)
            result = adset.api_update(params=updates)
            logger.info(f"Ad set {adset_id} aktualizován")
            return self._format_adset(result)
        except Exception as e:
            logger.error(f"Chyba při aktualizaci ad setu: {str(e)}")
            raise

    def validate_adset_update(self, adset_id, updates):
        """Validace aktualizace ad setu (Dry Run)"""
        try:
            adset = AdSet(adset_id)
            current = adset.api_get()

            simulated = self._format_adset(current)
            simulated['proposed_changes'] = updates
            simulated['validation'] = {'valid': True, 'warnings': [], 'errors': []}

            return simulated
        except Exception as e:
            logger.error(f"Chyba při validaci: {str(e)}")
            raise

    def update_ad(self, ad_id, updates):
        """Aktualizace ad"""
        try:
            ad = Ad(ad_id)
            result = ad.api_update(params=updates)
            logger.info(f"Ad {ad_id} aktualizován")
            return self._format_ad(result)
        except Exception as e:
            logger.error(f"Chyba při aktualizaci ad: {str(e)}")
            raise

    def validate_ad_update(self, ad_id, updates):
        """Validace aktualizace ad (Dry Run)"""
        try:
            ad = Ad(ad_id)
            current = ad.api_get()

            simulated = self._format_ad(current)
            simulated['proposed_changes'] = updates
            simulated['validation'] = {'valid': True, 'warnings': [], 'errors': []}

            return simulated
        except Exception as e:
            logger.error(f"Chyba při validaci: {str(e)}")
            raise

    # Pomocné metody pro formátování

    def _format_account(self, account):
        """Formátování údajů o účtu"""
        return {
            'id': account.get('id', ''),
            'name': account.get('name', ''),
            'status': account.get('account_status', ''),
            'currency': account.get('currency', ''),
            'timezone': account.get('timezone_name', ''),
            'amount_spent': account.get('amount_spent', '0'),
            'balance': account.get('balance', '0')
        }

    def _format_campaign(self, campaign):
        """Formátování údajů o kampani"""
        return {
            'id': campaign.get('id', ''),
            'name': campaign.get('name', ''),
            'status': campaign.get('status', ''),
            'effective_status': campaign.get('effective_status', ''),
            'objective': campaign.get('objective', ''),
            'daily_budget': campaign.get('daily_budget', '0'),
            'lifetime_budget': campaign.get('lifetime_budget', '0'),
            'created_time': campaign.get('created_time', ''),
            'updated_time': campaign.get('updated_time', ''),
            'start_time': campaign.get('start_time', ''),
            'stop_time': campaign.get('stop_time', '')
        }

    def _format_adset(self, adset):
        """Formátování údajů o ad setu"""
        return {
            'id': adset.get('id', ''),
            'name': adset.get('name', ''),
            'status': adset.get('status', ''),
            'effective_status': adset.get('effective_status', ''),
            'daily_budget': adset.get('daily_budget', '0'),
            'lifetime_budget': adset.get('lifetime_budget', '0'),
            'bid_amount': adset.get('bid_amount', '0'),
            'targeting': adset.get('targeting', {}),
            'optimization_goal': adset.get('optimization_goal', ''),
            'billing_event': adset.get('billing_event', '')
        }

    def _format_ad(self, ad):
        """Formátování údajů o ad"""
        return {
            'id': ad.get('id', ''),
            'name': ad.get('name', ''),
            'status': ad.get('status', ''),
            'effective_status': ad.get('effective_status', ''),
            'creative': ad.get('creative', {}),
            'created_time': ad.get('created_time', ''),
            'updated_time': ad.get('updated_time', '')
        }

    def _format_insights(self, insight):
        """Formátování insights dat"""
        return {
            'impressions': insight.get('impressions', '0'),
            'clicks': insight.get('clicks', '0'),
            'spend': insight.get('spend', '0'),
            'reach': insight.get('reach', '0'),
            'frequency': insight.get('frequency', '0'),
            'cpc': insight.get('cpc', '0'),
            'cpm': insight.get('cpm', '0'),
            'ctr': insight.get('ctr', '0'),
            'actions': insight.get('actions', []),
            'cost_per_action_type': insight.get('cost_per_action_type', []),
            'purchase_roas': insight.get('purchase_roas', [])
        }
