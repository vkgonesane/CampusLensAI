import copy
import json
import time

import httpx

from app.activity_sync import (
    fetch_activities,
    build_activity_event
)
from app.evidence_sync import (
    fetch_attachments,
    build_attachment_event
)
from app.integration_client import BASE_URL, get_headers


def verify(client, record_id, data):
    response = client.post(
        f"{BASE_URL}/audit/verify",
        json={
            "record_id": record_id,
            "data": data
        }
    )

    response.raise_for_status()

    return response.json()


def main():
    cases = []

    for activity in fetch_activities():
        original = build_activity_event(activity)

        modified = copy.deepcopy(original)

        modified["to_status"] = (
            "in_progress"
            if original["to_status"] == "closed"
            else "closed"
        )

        cases.append((
            f"campuslens-activity-{activity['id']}",
            original,
            modified,
            "workflow"
        ))

    for attachment in fetch_attachments():
        original = build_attachment_event(attachment)

        modified = copy.deepcopy(original)

        fingerprint = modified["sha256"]

        modified["sha256"] = (
            ("1" if fingerprint[0] == "0" else "0")
            + fingerprint[1:]
        )

        cases.append((
            f"campuslens-evidence-{attachment['id']}",
            original,
            modified,
            "evidence"
        ))

    summary = {
        "total_records": len(cases),
        "original_verified": 0,
        "original_failed": 0,
        "tampering_detected": 0,
        "tampering_missed": 0,
        "errors": 0
    }

    started = time.perf_counter()

    with httpx.Client(
        timeout=30,
        headers=get_headers()
    ) as client:

        for record_id, original, modified, category in cases:

            try:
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

                if original_ok:
                    summary["original_verified"] += 1
                else:
                    summary["original_failed"] += 1

                if tampering_ok:
                    summary["tampering_detected"] += 1
                else:
                    summary["tampering_missed"] += 1

                passed = original_ok and tampering_ok

                print(
                    f"{record_id}: "
                    f"{'PASS' if passed else 'FAIL'}"
                )

            except Exception as exc:
                summary["errors"] += 1

                print(
                    f"{record_id}: ERROR "
                    f"({type(exc).__name__})"
                )

    summary["duration_seconds"] = round(
        time.perf_counter() - started, 3
    )

    if cases:
        summary["tampering_detection_percent"] = round(
            summary["tampering_detected"]
            / len(cases) * 100, 2
        )

    print("\n" + "=" * 60)
    print(json.dumps(summary, indent=4))
    print("=" * 60)

    if (
        not cases
        or summary["original_failed"]
        or summary["tampering_missed"]
        or summary["errors"]
    ):
        raise SystemExit(1)

    print("ALL INTEGRATION INTEGRITY TESTS PASSED")


if __name__ == "__main__":
    main()
