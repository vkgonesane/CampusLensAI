import httpx
from uuid import uuid4

BASE_URL = "http://127.0.0.1:8001"

record_id = f"signal-test-{uuid4().hex}"

payload = {
    "record_id": record_id,
    "data": {
        "signal_id": 101,
        "event": "status_changed",
        "old_status": "assigned",
        "new_status": "in_progress",
        "actor_id": 12,
        "department": "Maintenance"
    }
}

with httpx.Client(timeout=90) as client:

    response = client.get(f"{BASE_URL}/health")
    assert response.status_code == 200, response.text
    print("PASS: Health check")

    response = client.post(
        f"{BASE_URL}/audit/record",
        json=payload
    )
    assert response.status_code == 201, response.text
    print("PASS: Audit record created")
    print(response.json())

    response = client.post(
        f"{BASE_URL}/audit/verify",
        json=payload
    )
    assert response.status_code == 200, response.text
    assert response.json()["verified"] is True
    print("PASS: Original data verified")

    modified = {
        "record_id": record_id,
        "data": {
            **payload["data"],
            "new_status": "closed"
        }
    }

    response = client.post(
        f"{BASE_URL}/audit/verify",
        json=modified
    )
    assert response.status_code == 200, response.text
    assert response.json()["verified"] is False
    assert response.json()["tampering_detected"] is True
    print("PASS: Tampering detected")

    response = client.get(
        f"{BASE_URL}/audit/records/{record_id}"
    )
    assert response.status_code == 200, response.text
    print("PASS: Audit record retrieved")

    response = client.post(
        f"{BASE_URL}/audit/record",
        json=payload
    )
    assert response.status_code == 409, response.text
    print("PASS: Duplicate record rejected")

    response = client.get(
        f"{BASE_URL}/audit/records/{uuid4().hex}"
    )
    assert response.status_code == 404, response.text
    print("PASS: Missing record handled correctly")

print("ALL 7 API TESTS PASSED")
