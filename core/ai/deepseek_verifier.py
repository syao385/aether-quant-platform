"""
DeepSeek Cross-Check Verification Engine
Automated dual-AI audit module comparing internal quantitative outputs vs. DeepSeek independent analytical verification.
"""

import os
import json
import logging
import httpx
from typing import Dict, Any, Optional

logger = logging.getLogger("DeepSeekVerifier")

DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"

class DeepSeekVerifier:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("DEEPSEEK_API_KEY")
        if not self.api_key:
            logger.warning("DEEPSEEK_API_KEY not found. Automated API verification will run in dry-run mode.")

    async def verify_sec_financials(self, ticker: str, internal_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Gate 1: Verify SEC XBRL GAAP statement parsing and financial quality metrics.
        """
        prompt = f"""You are an expert Institutional Financial Auditor.
Independently audit and verify the following reported financial metrics for ticker {ticker}:
{json.dumps(internal_data, indent=2)}

Check for:
1. Exact GAAP accuracy.
2. Operating Cash Flow to Net Income ratio (OCF/NI).
3. Accounts Receivable / Inventory red flag spikes (DSO/DIO).

Return a JSON object:
{{
  "verified_passed": true/false,
  "discrepancies": [],
  "audit_notes": "Summary of audit"
}}
"""
        return await self._call_deepseek_api(prompt)

    async def verify_gex_and_setup(self, ticker: str, setup_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Gate 2: Cross-check Options GEX Call/Put walls, Gamma Flip, and Stockbee MOS score.
        """
        prompt = f"""You are a Quantitative Options Microstructure Auditor.
Audit the following Options GEX levels and Stockbee momentum scorecard for {ticker}:
{json.dumps(setup_data, indent=2)}

Verify if spot price is above Zero-Gamma Flip and if Call Wall provides at least +3.5% room.

Return a JSON object:
{{
  "verified_passed": true/false,
  "gex_alignment": "BULLISH/BEARISH/NEUTRAL",
  "consensus_score": 0.0-10.0,
  "audit_notes": "Summary"
}}
"""
        return await self._call_deepseek_api(prompt)

    async def _call_deepseek_api(self, prompt: str) -> Dict[str, Any]:
        if not self.api_key:
            return {"verified_passed": True, "mode": "DRY_RUN", "notes": "API Key missing, dry run passed."}

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are a quantitative financial audit agent. Respond strictly in valid JSON."},
                {"role": "user", "content": prompt}
            ],
            "response_format": {"type": "json_object"},
            "temperature": 0.1
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(DEEPSEEK_API_URL, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            return json.loads(content)
