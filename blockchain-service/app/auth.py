import os
import secrets

from pathlib import Path
from dotenv import load_dotenv
from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader

BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("BLOCKCHAIN_API_KEY")

if not API_KEY or len(API_KEY) < 32:
    raise RuntimeError("Missing or insecure blockchain API key")

api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def require_api_key(
    provided_key: str = Security(api_key_header)
):
    if not provided_key or not secrets.compare_digest(
        provided_key.encode("utf-8"),
        API_KEY.encode("utf-8")
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key"
        )

    return True
