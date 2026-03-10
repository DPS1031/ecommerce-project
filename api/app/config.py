import os
from dotenv import load_dotenv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=env_path)


class Settings:

    DATABASE_URL = str(os.getenv("DATABASE_URL"))
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "AfEZmLorN1nfCi9FzcZ5yygPLSB735wHbB6bQ8BQ6dN")
    JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
    JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", 10080))

    CORS_ORIGINS = os.getenv(
        "CORS_ORIGINS", "http://localhost:4200,http://localhost:4201"
    ).split(",")


settings = Settings()
