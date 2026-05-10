import anthropic
import json
from config import ANTHROPIC_API_KEY

_client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

_SYSTEM_PROMPT = """You are a financial news sentiment analyst.
Given a list of stock news headlines, respond with ONLY valid JSON in this exact format:
{
  "overall": "positive" | "negative" | "neutral",
  "score": <float between -1.0 and 1.0>,
  "summary": "<one sentence summary in Thai>",
  "headlines": [
    {"title": "<shortened title>", "sentiment": "positive" | "negative" | "neutral"}
  ]
}
No extra text outside the JSON."""


def analyze_sentiment(news_titles: list[str]) -> dict:
    if not news_titles:
        return {
            "overall": "neutral",
            "score": 0.0,
            "summary": "ไม่มีข่าวล่าสุด",
            "headlines": [],
        }

    response = _client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=512,
        system=[
            {
                "type": "text",
                "text": _SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {
                "role": "user",
                "content": f"Analyze these {len(news_titles)} headlines:\n"
                + "\n".join(f"- {t}" for t in news_titles),
            }
        ],
    )

    return json.loads(response.content[0].text)
