import httpx
from uuid import uuid4
from dotenv import dotenv_values

BASE_URL = "http://127.0.0.1:8001"

api_key = dotenv_values(".env")["BLOCKCHAIN_API_KEY"]

headers = {"X-API-Key": api_key}

record_id = f"authenticated-test-{uuid4().hex}"

payload = {
    "record_id": record_id,
    "data": {
        "signal_id": 301,
        "event": "status_changed",
        "old_status": "assigned",
        "new_status": "in_progress",
        "actor_id": 12
    }
}

with httpx.Client(timeout=90) as client:

    response = client.post(
        f"{BASE_URL}/audit/record",
        json=payload
    )
    assert response.status_code == 401, response.text
    print("PASS: Missing API key rejected")

    response = client.post(
        f"{BASE_URL}/audit/record",
        json=payload,
        headers={"X-API-Key": "invalid-key"}
    )
    assert response.status_code == 401, response.text
    print("PASS: Invalid API key rejected")

    response = client.post(
        f"{BASE_URL}/audit/record",
        json=payload,
        headers=headers
    )
    assert response.status_code == 201, response.text
    assert response.json()["status"] == "confirmed"
    print("PASS: Authenticated audit recorded")

    response = client.get(
        f"{BASE_URL}/audit/local/{record_id}",
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["status"] == "confirmed"
    print("PASS: Persistent record retrieved")

    response = client.get(
        f"{BASE_URL}/audit/records/{record_id}",
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["exists"] is True
    print("PASS: On-chain record retrieved")

    response = client.get(
        f"{BASE_URL}/audit/integrity/{record_id}",
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["verified"] is True
    assert response.json()["local_hash_matches"] is True
    print("PASS: Stored record integrity verified")

    response = client.post(
        f"{BASE_URL}/audit/verify",
        json=payload,
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["verified"] is True
    print("PASS: Original payload verified")

    modified = {
        "record_id": record_id,
        "data": {
            **payload["data"],
            "new_status": "closed"
        }
    }

    response = client.post(
        f"{BASE_URL}/audit/verify",
        json=modified,
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["tampering_detected"] is True
    print("PASS: Modified payload detected")

    response = client.get(
        f"{BASE_URL}/audit/history/301",
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert any(
        r["record_id"] == record_id
        for r in response.json()["records"]
    )
    print("PASS: Signal audit history retrieved")

    response = client.post(
        f"{BASE_URL}/audit/record",
        json=payload,
        headers=headers
    )
    assert response.status_code == 409, response.text
    print("PASS: Duplicate record rejected")

    response = client.get(
        f"{BASE_URL}/audit/pending",
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json() == []
    print("PASS: Pending records endpoint")

    response = client.post(
        f"{BASE_URL}/audit/recover",
        headers=headers
    )
    assert response.status_code == 200, response.text
    assert response.json()["pending"] == 0
    print("PASS: Recovery endpoint")

print("ALL 12 AUTHENTICATED API TESTS PASSED")
