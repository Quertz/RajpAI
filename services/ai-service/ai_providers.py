"""
AI Providers - OpenAI, Gemini, Claude
Implementace jednotlivých AI providerů pro analýzu kampaní
"""

import os
import json
import logging
from abc import ABC, abstractmethod

logger = logging.getLogger(__name__)


class AIProvider(ABC):
    """Abstraktní třída pro AI providery"""

    @abstractmethod
    def analyze_campaigns(self, campaigns, insights, optimization_goals):
        """Analýza kampaní a generování návrhů"""
        pass

    @abstractmethod
    def optimize_single_campaign(self, campaign, insights):
        """Optimalizace jednotlivé kampaně"""
        pass

    @abstractmethod
    def is_available(self):
        """Kontrola dostupnosti providera"""
        pass

    @abstractmethod
    def get_model_name(self):
        """Název použitého modelu"""
        pass


class OpenAIProvider(AIProvider):
    """OpenAI GPT provider"""

    def __init__(self, api_key):
        self.api_key = api_key
        self.model = os.getenv('OPENAI_MODEL', 'gpt-4-turbo-preview')

        if api_key:
            from openai import OpenAI
            self.client = OpenAI(api_key=api_key)
        else:
            self.client = None
            logger.warning("OpenAI API klíč není nastaven")

    def is_available(self):
        return self.client is not None

    def get_model_name(self):
        return self.model

    def analyze_campaigns(self, campaigns, insights, optimization_goals):
        """Analýza kampaní pomocí OpenAI"""
        if not self.client:
            raise Exception("OpenAI klient není inicializován")

        try:
            # Příprava promptu
            prompt = self._build_analysis_prompt(campaigns, insights, optimization_goals)

            # Volání OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )

            # Parsování odpovědi
            result = json.loads(response.choices[0].message.content)
            return result

        except Exception as e:
            logger.error(f"OpenAI API chyba: {str(e)}")
            raise

    def optimize_single_campaign(self, campaign, insights):
        """Optimalizace jednotlivé kampaně"""
        if not self.client:
            raise Exception("OpenAI klient není inicializován")

        try:
            prompt = self._build_single_campaign_prompt(campaign, insights)

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )

            result = json.loads(response.choices[0].message.content)
            return result

        except Exception as e:
            logger.error(f"OpenAI API chyba: {str(e)}")
            raise

    def optimize_adset(self, adset, insights):
        """Optimalizace ad setu"""
        if not self.client:
            raise Exception("OpenAI klient není inicializován")

        try:
            prompt = self._build_adset_prompt(adset, insights)

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": self._get_system_prompt()
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
                response_format={"type": "json_object"}
            )

            result = json.loads(response.choices[0].message.content)
            return result

        except Exception as e:
            logger.error(f"OpenAI API chyba: {str(e)}")
            raise

    def _get_system_prompt(self):
        """Systémový prompt pro OpenAI"""
        return """Jsi expert na optimalizaci Meta reklamních kampaní pro e-commerce.

Tvým úkolem je analyzovat kampaně a navrhnout konkrétní optimalizace zaměřené na:
- Maximalizaci počtu konverzí
- Maximalizaci obratu (revenue)
- Minimalizaci nákladů (spend)
- Dosažení ideálního ROAS 4.0+ pro Meta reklamy v roce 2026
- Dosažení conversion rate 2%+
- Optimalizaci CPC a CPM

Vždy odpovídej ve formátu JSON s následující strukturou:
{
  "summary": "Stručné shrnutí analýzy",
  "overall_performance": {
    "status": "good|warning|critical",
    "metrics": {...}
  },
  "suggestions": [
    {
      "campaign_id": "ID kampaně",
      "priority": "high|medium|low",
      "type": "budget|targeting|creative|bidding|schedule",
      "issue": "Popis problému",
      "recommendation": "Konkrétní doporučení",
      "expected_impact": "Očekávaný dopad",
      "action": {
        "field": "název pole k úpravě",
        "current_value": "aktuální hodnota",
        "proposed_value": "navrhovaná hodnota"
      }
    }
  ]
}"""

    def _build_analysis_prompt(self, campaigns, insights, optimization_goals):
        """Sestavení promptu pro analýzu"""
        return f"""Analyzuj následující Meta reklamní kampaně pro e-commerce a navrhni optimalizace.

KAMPANĚ:
{json.dumps(campaigns, indent=2, ensure_ascii=False)}

INSIGHTS (statistiky):
{json.dumps(insights, indent=2, ensure_ascii=False)}

CÍLOVÉ METRIKY:
{json.dumps(optimization_goals, indent=2, ensure_ascii=False)}

IDEÁLNÍ HODNOTY PRO ROK 2026:
- ROAS: 4.0+ (Meta Ads)
- Conversion Rate: 2.0%+
- CPC: co nejnižší
- CTR: 1.5%+

Navrhni konkrétní změny pro zlepšení výkonu kampaní."""

    def _build_single_campaign_prompt(self, campaign, insights):
        """Prompt pro optimalizaci jednotlivé kampaně"""
        return f"""Analyzuj tuto konkrétní Meta reklamní kampaň a navrhni optimalizace.

KAMPAŇ:
{json.dumps(campaign, indent=2, ensure_ascii=False)}

STATISTIKY:
{json.dumps(insights, indent=2, ensure_ascii=False)}

Zaměř se na konkrétní problémy a navrhni řešení."""

    def _build_adset_prompt(self, adset, insights):
        """Prompt pro optimalizaci ad setu"""
        return f"""Analyzuj tento Meta ad set a navrhni optimalizace.

AD SET:
{json.dumps(adset, indent=2, ensure_ascii=False)}

STATISTIKY:
{json.dumps(insights, indent=2, ensure_ascii=False)}

Zaměř se na targeting, bidding a budget."""


class GeminiProvider(AIProvider):
    """Google Gemini provider"""

    def __init__(self, api_key):
        self.api_key = api_key
        self.model_name = os.getenv('GEMINI_MODEL', 'gemini-pro')

        if api_key:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(self.model_name)
        else:
            self.model = None
            logger.warning("Gemini API klíč není nastaven")

    def is_available(self):
        return self.model is not None

    def get_model_name(self):
        return self.model_name

    def analyze_campaigns(self, campaigns, insights, optimization_goals):
        """Analýza kampaní pomocí Gemini"""
        if not self.model:
            raise Exception("Gemini model není inicializován")

        try:
            prompt = f"""Jsi expert na Meta reklamní kampaně. Analyzuj tyto kampaně a navrhni optimalizace ve formátu JSON.

KAMPANĚ:
{json.dumps(campaigns, indent=2, ensure_ascii=False)}

INSIGHTS:
{json.dumps(insights, indent=2, ensure_ascii=False)}

CÍLOVÉ METRIKY:
{json.dumps(optimization_goals, indent=2, ensure_ascii=False)}

Odpověz ve formátu JSON s klíči: summary, overall_performance, suggestions"""

            response = self.model.generate_content(prompt)
            result = self._parse_gemini_response(response.text)
            return result

        except Exception as e:
            logger.error(f"Gemini API chyba: {str(e)}")
            raise

    def optimize_single_campaign(self, campaign, insights):
        """Optimalizace jednotlivé kampaně"""
        if not self.model:
            raise Exception("Gemini model není inicializován")

        try:
            prompt = f"""Analyzuj tuto Meta kampaň a navrhni optimalizace ve formátu JSON.

KAMPAŇ:
{json.dumps(campaign, indent=2, ensure_ascii=False)}

STATISTIKY:
{json.dumps(insights, indent=2, ensure_ascii=False)}

Odpověz ve formátu JSON."""

            response = self.model.generate_content(prompt)
            result = self._parse_gemini_response(response.text)
            return result

        except Exception as e:
            logger.error(f"Gemini API chyba: {str(e)}")
            raise

    def optimize_adset(self, adset, insights):
        """Optimalizace ad setu"""
        if not self.model:
            raise Exception("Gemini model není inicializován")

        try:
            prompt = f"""Analyzuj tento Meta ad set a navrhni optimalizace.

AD SET:
{json.dumps(adset, indent=2, ensure_ascii=False)}

Odpověz ve formátu JSON."""

            response = self.model.generate_content(prompt)
            result = self._parse_gemini_response(response.text)
            return result

        except Exception as e:
            logger.error(f"Gemini API chyba: {str(e)}")
            raise

    def _parse_gemini_response(self, text):
        """Parsování odpovědi z Gemini"""
        try:
            # Odstranění markdown code blocků pokud existují
            if '```json' in text:
                text = text.split('```json')[1].split('```')[0]
            elif '```' in text:
                text = text.split('```')[1].split('```')[0]

            return json.loads(text.strip())
        except json.JSONDecodeError:
            logger.error(f"Nepodařilo se parsovat JSON z Gemini: {text[:200]}")
            return {
                'summary': 'Chyba při parsování odpovědi',
                'suggestions': []
            }


class ClaudeProvider(AIProvider):
    """Anthropic Claude provider"""

    def __init__(self, api_key):
        self.api_key = api_key
        self.model = os.getenv('ANTHROPIC_MODEL', 'claude-3-5-sonnet-20241022')

        if api_key:
            from anthropic import Anthropic
            self.client = Anthropic(api_key=api_key)
        else:
            self.client = None
            logger.warning("Anthropic API klíč není nastaven")

    def is_available(self):
        return self.client is not None

    def get_model_name(self):
        return self.model

    def analyze_campaigns(self, campaigns, insights, optimization_goals):
        """Analýza kampaní pomocí Claude"""
        if not self.client:
            raise Exception("Claude klient není inicializován")

        try:
            prompt = f"""Analyzuj následující Meta reklamní kampaně pro e-commerce a navrhni optimalizace.

KAMPANĚ:
{json.dumps(campaigns, indent=2, ensure_ascii=False)}

INSIGHTS:
{json.dumps(insights, indent=2, ensure_ascii=False)}

CÍLOVÉ METRIKY:
{json.dumps(optimization_goals, indent=2, ensure_ascii=False)}

Odpověz ve formátu JSON s následující strukturou:
{{
  "summary": "Shrnutí",
  "overall_performance": {{"status": "...", "metrics": {{}}}},
  "suggestions": [...]
}}"""

            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            result = json.loads(response.content[0].text)
            return result

        except Exception as e:
            logger.error(f"Claude API chyba: {str(e)}")
            raise

    def optimize_single_campaign(self, campaign, insights):
        """Optimalizace jednotlivé kampaně"""
        if not self.client:
            raise Exception("Claude klient není inicializován")

        try:
            prompt = f"""Analyzuj tuto Meta kampaň a navrhni optimalizace.

KAMPAŇ:
{json.dumps(campaign, indent=2, ensure_ascii=False)}

STATISTIKY:
{json.dumps(insights, indent=2, ensure_ascii=False)}

Odpověz ve formátu JSON."""

            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt}]
            )

            result = json.loads(response.content[0].text)
            return result

        except Exception as e:
            logger.error(f"Claude API chyba: {str(e)}")
            raise

    def optimize_adset(self, adset, insights):
        """Optimalizace ad setu"""
        if not self.client:
            raise Exception("Claude klient není inicializován")

        try:
            prompt = f"""Analyzuj tento Meta ad set a navrhni optimalizace.

AD SET:
{json.dumps(adset, indent=2, ensure_ascii=False)}

Odpověď ve formátu JSON."""

            response = self.client.messages.create(
                model=self.model,
                max_tokens=4096,
                messages=[{"role": "user", "content": prompt}]
            )

            result = json.loads(response.content[0].text)
            return result

        except Exception as e:
            logger.error(f"Claude API chyba: {str(e)}")
            raise
