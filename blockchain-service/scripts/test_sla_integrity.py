import copy
import json
import httpx

from app.integration_client import BASE_URL, get_headers
from app.activity_sync import fetch_activities
from scripts.test_integration import verify


def main():
    summary = {
        "total": 0,
        "original_verified": 0,
        "tampering_detected": 0,
        "failed": 0
    }

    with httpx.Client(
        timeout=30,
        headers=get_headers()
    ) as client:

        for activity in fetch_activities():
            if (
                activity["action"] != "sla_breached"
                and activity["to_status"] != "closed"
            ):
                continue

            record_id = f"campuslens-sla-{activity['id']}"

            summary["total"] += 1

            response = client.get(
                f"{BASE_URL}/audit/local/{record_id}"
            )

            response.raise_for_status()

            original = json.loads(
                response.json()["payload"]
            )

            modified = copy.deepcopy(original)

            modified["sla_breached"] = (
                not original["sla_breached"]
            )

            original_result = verify(
                client, record_id, original
            )

            modified_result = verify(
                client, record_id, modified
            )

            original_ok = (
                original_result["exists"]
                and original_result["verified"]
            )

            tampering_ok = (
                modified_result["exists"]
                and not modified_result["verified"]
                and modified_result["tampering_detected"]
            )

            summary["original_verified"] += int(original_ok)
            summary["tampering_detected"] += int(tampering_ok)

            passed = original_ok and tampering_ok

            summary["failed"] += int(not passed)

            print(
                f"{record_id}: "
                f"{'PASS' if passed else 'FAIL'}"
            )

    print(json.dumps(summary, indent=4))

    if summary["failed"] or not summary["total"]:
        raise SystemExit(1)

    print("ALL SLA INTEGRITY TESTS PASSED")


if __name__ == "__main__":
    main()
