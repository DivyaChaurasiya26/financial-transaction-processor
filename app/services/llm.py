import os
import json

import google.generativeai as genai

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential
)

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.0-flash"
)
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=2
    )
)
def classify_transactions_batch(
    transactions
):

    prompt = f"""
You are a transaction classifier.

Classify each transaction into ONE category:

Food
Shopping
Travel
Transport
Utilities
Cash Withdrawal
Entertainment
Other

Return ONLY valid JSON.

Input:

{json.dumps(transactions, indent=2)}
"""

    response = model.generate_content(
    prompt
)

    text = response.text

    text = text.replace(
    "```json",
    ""
)

    text = text.replace(
    "```",
    ""
)

    return json.loads(
    text.strip()
)


@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=2
    )
)
def generate_narrative_summary(
    total_inr,
    total_usd,
    anomaly_count,
    top_merchants
):

    prompt = f"""
Return ONLY JSON.

{{
  "narrative":"2-3 sentence summary",
  "risk_level":"low|medium|high"
}}

Data:

Total INR Spend: {total_inr}

Total USD Spend: {total_usd}

Anomalies: {anomaly_count}

Top Merchants:
{top_merchants}
"""

    response = model.generate_content(
        prompt
    )

    text = response.text

    text = text.replace(
        "```json",
        ""
    )

    text = text.replace(
        "```",
        ""
    )

    return json.loads(
        text.strip()
    )