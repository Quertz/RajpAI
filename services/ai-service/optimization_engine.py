"""
Optimization Engine - Offline pravidla pro optimalizaci
Použití při výpadku připojení k AI službám
"""

import logging
import os

logger = logging.getLogger(__name__)


class OptimizationEngine:
    """Engine pro aplikaci základních optimalizačních pravidel"""

    def __init__(self):
        self.rules = self._load_offline_rules()

    def _load_offline_rules(self):
        """Načtení základních pravidel ze shared/basics.txt"""
        rules_path = '/app/shared/basics.txt'
        if not os.path.exists(rules_path):
            logger.warning(f"Soubor s pravidly neexistuje: {rules_path}")
            return self._get_default_rules()

        try:
            with open(rules_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Zde by byla logika pro parsování pravidel
                return self._get_default_rules()
        except Exception as e:
            logger.error(f"Chyba při načítání pravidel: {str(e)}")
            return self._get_default_rules()

    def _get_default_rules(self):
        """Výchozí optimalizační pravidla pro rok 2026"""
        return {
            'target_roas': 4.0,
            'min_roas': 2.5,
            'target_conversion_rate': 2.0,
            'min_conversion_rate': 1.0,
            'max_cpc': 50.0,
            'max_cpm': 100.0,
            'min_ctr': 1.5,
            'daily_budget_min': 100.0,
            'frequency_max': 3.0
        }

    def apply_offline_rules(self, campaign, insights):
        """Aplikace offline pravidel na kampaň"""
        suggestions = {
            'campaign_id': campaign.get('id'),
            'campaign_name': campaign.get('name'),
            'suggestions': []
        }

        # Parsování insights
        if not insights or len(insights) == 0:
            return {
                'summary': 'Nedostatečná data pro analýzu',
                'suggestions': []
            }

        insight = insights[0] if isinstance(insights, list) else insights

        # Konverze na float
        spend = float(insight.get('spend', 0))
        cpc = float(insight.get('cpc', 0))
        cpm = float(insight.get('cpm', 0))
        ctr = float(insight.get('ctr', 0))
        frequency = float(insight.get('frequency', 0))

        # Pravidlo 1: Vysoký CPC
        if cpc > self.rules['max_cpc']:
            suggestions['suggestions'].append({
                'priority': 'high',
                'type': 'bidding',
                'issue': f'CPC ({cpc:.2f} Kč) je příliš vysoký',
                'recommendation': f'Snížit bid nebo optimalizovat targeting. Ideální CPC by měl být pod {self.rules["max_cpc"]} Kč',
                'expected_impact': 'Snížení nákladů o 20-30%',
                'action': {
                    'field': 'bid_strategy',
                    'current_value': 'current',
                    'proposed_value': 'LOWEST_COST_WITH_BID_CAP'
                }
            })

        # Pravidlo 2: Vysoký CPM
        if cpm > self.rules['max_cpm']:
            suggestions['suggestions'].append({
                'priority': 'medium',
                'type': 'targeting',
                'issue': f'CPM ({cpm:.2f} Kč) je příliš vysoký',
                'recommendation': 'Rozšířit cílové publikum nebo upravit creative',
                'expected_impact': 'Snížení nákladů na dosah o 15-25%',
                'action': {
                    'field': 'targeting',
                    'current_value': 'narrow',
                    'proposed_value': 'broader'
                }
            })

        # Pravidlo 3: Nízký CTR
        if ctr < self.rules['min_ctr']:
            suggestions['suggestions'].append({
                'priority': 'high',
                'type': 'creative',
                'issue': f'CTR ({ctr:.2f}%) je příliš nízký',
                'recommendation': 'Otestovat nové kreativy, vylepšit copy a call-to-action',
                'expected_impact': 'Zvýšení CTR o 50-100%',
                'action': {
                    'field': 'creative',
                    'current_value': 'current',
                    'proposed_value': 'test_new_variants'
                }
            })

        # Pravidlo 4: Vysoká frekvence
        if frequency > self.rules['frequency_max']:
            suggestions['suggestions'].append({
                'priority': 'medium',
                'type': 'schedule',
                'issue': f'Frekvence ({frequency:.2f}) je příliš vysoká - ad fatigue',
                'recommendation': 'Rozšířit publikum nebo rotovat kreativy častěji',
                'expected_impact': 'Snížení únavy z reklam, zvýšení CTR',
                'action': {
                    'field': 'audience',
                    'current_value': 'current',
                    'proposed_value': 'expand'
                }
            })

        # Pravidlo 5: Nízký denní budget
        daily_budget = float(campaign.get('daily_budget', 0))
        if 0 < daily_budget < self.rules['daily_budget_min']:
            suggestions['suggestions'].append({
                'priority': 'medium',
                'type': 'budget',
                'issue': f'Denní budget ({daily_budget:.0f} Kč) je příliš nízký',
                'recommendation': f'Zvýšit denní budget alespoň na {self.rules["daily_budget_min"]:.0f} Kč pro lepší výsledky',
                'expected_impact': 'Stabilnější delivery a lepší learning phase',
                'action': {
                    'field': 'daily_budget',
                    'current_value': str(int(daily_budget)),
                    'proposed_value': str(int(self.rules['daily_budget_min']))
                }
            })

        return {
            'summary': f'Nalezeno {len(suggestions["suggestions"])} doporučení na základě offline pravidel',
            'source': 'offline_rules',
            'suggestions': suggestions['suggestions']
        }

    def apply_offline_rules_adset(self, adset, insights):
        """Aplikace offline pravidel na ad set"""
        suggestions = {
            'adset_id': adset.get('id'),
            'adset_name': adset.get('name'),
            'suggestions': []
        }

        # Kontrola budgetu
        daily_budget = float(adset.get('daily_budget', 0))
        if 0 < daily_budget < self.rules['daily_budget_min']:
            suggestions['suggestions'].append({
                'priority': 'medium',
                'type': 'budget',
                'issue': 'Nízký denní budget',
                'recommendation': f'Zvýšit na minimálně {self.rules["daily_budget_min"]:.0f} Kč',
                'action': {
                    'field': 'daily_budget',
                    'current_value': str(int(daily_budget)),
                    'proposed_value': str(int(self.rules['daily_budget_min']))
                }
            })

        # Kontrola optimization goal
        opt_goal = adset.get('optimization_goal', '')
        if opt_goal not in ['OFFSITE_CONVERSIONS', 'VALUE']:
            suggestions['suggestions'].append({
                'priority': 'high',
                'type': 'optimization',
                'issue': f'Optimization goal "{opt_goal}" není ideální pro e-commerce',
                'recommendation': 'Použít OFFSITE_CONVERSIONS nebo VALUE pro maximalizaci konverzí',
                'action': {
                    'field': 'optimization_goal',
                    'current_value': opt_goal,
                    'proposed_value': 'OFFSITE_CONVERSIONS'
                }
            })

        return {
            'summary': f'Nalezeno {len(suggestions["suggestions"])} doporučení pro ad set',
            'source': 'offline_rules',
            'suggestions': suggestions['suggestions']
        }
