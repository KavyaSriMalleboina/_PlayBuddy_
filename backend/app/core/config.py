import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[3]

load_dotenv(BASE_DIR / ".env")

DB_URL = os.getenv("DB_URL")

if not DB_URL:
    raise ValueError("DB_URL is not configured")

if DB_URL.startswith("postgresql://"):
    DB_URL = DB_URL.replace(
        "postgresql://",
        "postgresql+psycopg2://",
        1
    )

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY is not configured")

ALGORITHM = os.getenv("ALGORITHM", "HS256")

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 1440)
)

GEMINI_MODEL = os.getenv("GEMINI_MODEL")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:5173"
    ).split(",")
]


# COOKIE
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

COOKIE_SECURE = ENVIRONMENT == "production"

COOKIE_SAMESITE = os.getenv(
    "COOKIE_SAMESITE",
    "lax"
)