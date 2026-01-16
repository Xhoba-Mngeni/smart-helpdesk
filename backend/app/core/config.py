import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "")
JWT_SECRET = os.getenv("JWT_SECRET", "")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
AI_PROVIDER = os.getenv("AI_PROVIDER", "oracle")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
APP_ENV = os.getenv("APP_ENV", "development")
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")
CORS_ALLOW_ORIGINS = [o.strip() for o in os.getenv("CORS_ALLOW_ORIGINS", "*").split(",")] if os.getenv("CORS_ALLOW_ORIGINS") else ["*"]
CLIENT_USERNAME = os.getenv("CLIENT_USERNAME", "")
CLIENT_PASSWORD = os.getenv("CLIENT_PASSWORD", "")
