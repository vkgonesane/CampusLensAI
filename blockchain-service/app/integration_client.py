import httpx
from pathlib import Path
from dotenv import dotenv_values


BASE_DIR = Path(__file__).resolve().parent.parent

BASE_URL = "http://127.0.0.1:8001"


def get_headers():
    api_key = dotenv_values(
        BASE_DIR / ".env"
    ).get("BLOCKCHAIN_API_KEY")

    if not api_key:
        raise RuntimeError("Blockchain API key missing")

    return {"X-API-Key": api_key}


def submit_audit(record_id, data):
    payload = {
        "record_id": record_id,
        "data": data
    }

    with httpx.Client(
        timeout=90,
        headers=get_headers()
    ) as client:

        response = client.post(
            f"{BASE_URL}/audit/record",
            json=payload
        )

        if response.status_code == 201:
            return {
                "record_id": record_id,
                "status": "recorded"
            }

        if response.status_code == 409:
            verification = client.post(
                f"{BASE_URL}/audit/verify",
                json=payload
            )

            verification.raise_for_status()

            result = verification.json()

            if result["verified"]:
                status = "already_verified"
            elif result["tampering_detected"]:
                status = "integrity_mismatch"
            else:
                status = "pending_or_missing"

            return {
                "record_id": record_id,
                "status": status
            }

        response.raise_for_status()

        raise RuntimeError("Unexpected audit response")
