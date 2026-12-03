import json
import math
import time
import statistics
from uuid import uuid4
from pathlib import Path

import httpx

from app.integration_client import BASE_URL, get_headers


SAMPLE_COUNT = 30


def summarize(values):
    ordered = sorted(values)

    p95_index = math.ceil(
        len(ordered) * 0.95
    ) - 1

    return {
        "samples": len(values),
        "minimum": round(min(values), 3),
        "maximum": round(max(values), 3),
        "mean": round(statistics.mean(values), 3),
        "median": round(statistics.median(values), 3),
        "p95": round(ordered[p95_index], 3),
        "standard_deviation": round(
            statistics.pstdev(values), 3
        )
    }


def main():
    recording_times = []
    verification_times = []
    gas_values = []
    samples = []

    with httpx.Client(
        timeout=90,
        headers=get_headers()
    ) as client:

        for index in range(SAMPLE_COUNT):
            record_id = f"benchmark-{uuid4().hex}"

            payload = {
                "record_id": record_id,
                "data": {
                    "source": "synthetic_benchmark",
                    "event": "status_changed",
                    "signal_id": 900000 + index,
                    "from_status": "assigned",
                    "to_status": "in_progress",
                    "actor_id": 1
                }
            }

            started = time.perf_counter()

            response = client.post(
                f"{BASE_URL}/audit/record",
                json=payload
            )

            recording_ms = (
                time.perf_counter() - started
            ) * 1000

            response.raise_for_status()

            if response.status_code != 201:
                raise RuntimeError("Unexpected record status")

            record = response.json()

            if record["status"] != "confirmed":
                raise RuntimeError("Transaction not confirmed")

            gas = record["gas_used"]

            started = time.perf_counter()

            verification = client.post(
                f"{BASE_URL}/audit/verify",
                json=payload
            )

            verification_ms = (
                time.perf_counter() - started
            ) * 1000

            verification.raise_for_status()

            if not verification.json()["verified"]:
                raise RuntimeError("Verification failed")

            recording_times.append(recording_ms)
            verification_times.append(verification_ms)
            gas_values.append(gas)

            samples.append({
                "record_id": record_id,
                "recording_ms": recording_ms,
                "verification_ms": verification_ms,
                "gas_used": gas,
                "transaction_hash": record["transaction_hash"]
            })

            print(
                f"Sample {index + 1}/{SAMPLE_COUNT}: "
                f"record={recording_ms:.2f}ms, "
                f"verify={verification_ms:.2f}ms, "
                f"gas={gas}"
            )

    report = {
        "network": "Local Hardhat Ethereum",
        "sample_count": SAMPLE_COUNT,
        "successful_transactions": len(samples),
        "recording_latency_ms": summarize(recording_times),
        "verification_latency_ms": summarize(verification_times),
        "gas_consumption": summarize(gas_values),
        "total_gas_used": sum(gas_values),
        "samples": samples
    }

    output = Path("benchmark_results.json")

    output.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    print("\n" + "=" * 60)

    print(json.dumps({
        key: value
        for key, value in report.items()
        if key != "samples"
    }, indent=4))

    print("=" * 60)
    print(f"Results saved to {output}")


if __name__ == "__main__":
    main()
