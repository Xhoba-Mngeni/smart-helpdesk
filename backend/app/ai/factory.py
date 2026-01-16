from backend.app.core.config import AI_PROVIDER
from backend.app.ai.providers import OpenAIProvider, OracleProvider

def get_ai_provider():
    if AI_PROVIDER == "openai":
        return OpenAIProvider()
    return OracleProvider()
