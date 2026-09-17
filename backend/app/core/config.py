import os
from functools import lru_cache
from dotenv import load_dotenv

load_dotenv()


class Settings:
 

    # --- Groq / LLM ---
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_TRIAGE_MODEL: str = os.getenv("GROQ_TRIAGE_MODEL", "openai/gpt-oss-20b")
    GROQ_REASONING_MODEL: str = os.getenv(
        "GROQ_REASONING_MODEL", "openai/gpt-oss-120b"
    )

    # --- Auth ---
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev-secret-change-me")
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 8

    # --- CORS ---
    FRONTEND_ORIGIN: str = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")


@lru_cache
def get_settings() -> Settings:
    return Settings()