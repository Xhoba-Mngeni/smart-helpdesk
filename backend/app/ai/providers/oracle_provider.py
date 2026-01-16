from backend.app.ai.base import AIProvider

class OracleProvider(AIProvider):
    def analyze_ticket(self, text: str) -> dict:
        t = text.lower()
        if any(k in t for k in ["unusable", "blocked", "blocker", "crash", "cannot", "can't login"]):
            return {"priority": "High", "suggestion": "Escalate to support. Check service status, collect logs, and restore access."}
        if any(k in t for k in ["slow", "lag", "degraded", "performance", "timeout"]):
            return {"priority": "Medium", "suggestion": "Check network and resource usage. Clear cache and retry."}
        return {"priority": "Low", "suggestion": "Provide guidance and schedule a fix in the next update."}
