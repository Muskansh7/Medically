
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = "Medically API"

    REDIS_URL = os.getenv(
        "REDIS_URL",
        "redis://localhost:6379/0"
    )

    RATE_LIMIT = int(os.getenv("RATE_LIMIT", "10"))
    RATE_WINDOW = int(os.getenv("RATE_WINDOW", "60"))

    FRONTEND_URL = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173"
    )

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    MAX_QUERY_LENGTH = int(
        os.getenv("MAX_QUERY_LENGTH", "5000")
    )


settings = Settings()
