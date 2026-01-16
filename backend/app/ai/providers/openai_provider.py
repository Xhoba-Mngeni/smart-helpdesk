import json
from typing import Any
from openai import OpenAI
from backend.app.ai.base import AIProvider
from backend.app.core.config import OPENAI_API_KEY, OPENAI_MODEL

class OpenAIProvider(AIProvider):
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

    def analyze_ticket(self, text: str) -> dict:
        if not self.client:
            return {"priority": "Medium", "suggestion": "No automated suggestion available"}
        prompt = "You are an IT helpdesk assistant.\n\nAnalyze the user's help ticket and return:\n1. A priority level: High, Medium, or Low\n2. A short suggested solution (1–3 sentences)\n\nRules:\n- High: system unusable, blocking work\n- Medium: degraded performance\n- Low: minor inconvenience\n\nRespond ONLY in valid JSON:\n{\n  \"priority\": \"High | Medium | Low\",\n  \"suggestion\": \"text\"\n}\n\nTicket:\n" + text
        try:
            resp = self.client.chat.completions.create(model=OPENAI_MODEL, messages=[{"role": "system", "content": "You are an IT helpdesk assistant."}, {"role": "user", "content": prompt}], temperature=0)
            content = resp.choices[0].message.content
            data = json.loads(content)
            pr = data.get("priority")
            sg = data.get("suggestion")
            if pr not in {"High", "Medium", "Low"} or not isinstance(sg, str) or not sg:
                return {"priority": "Medium", "suggestion": "No automated suggestion available"}
            return {"priority": pr, "suggestion": sg}
        except Exception:
            return {"priority": "Medium", "suggestion": "No automated suggestion available"}
