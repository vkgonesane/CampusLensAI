import argparse
import json
import time
from datetime import datetime, timezone

from app.activity_sync import sync_activities
from app.evidence_sync import sync_evidence
from app.sla_sync import sync_sla


def run_sync():
    started = time.perf_counter()

    print("\n" + "=" * 60)
    print("CampusLens Blockchain Synchronization")
    print(datetime.now(timezone.utc).isoformat())
    print("=" * 60)

    results = {}

    modules = {
        "activities": sync_activities,
        "evidence": sync_evidence,
        "sla": sync_sla
    }

    successful = True

    for name, sync_function in modules.items():
        print(f"\nSynchronizing {name}...")

        try:
            summary = sync_function()

            results[name] = summary

            verified = (
                summary["recorded"]
                + summary["already_verified"]
            )

            if verified != summary["total"]:
                successful = False

        except Exception as exc:
            successful = False

            results[name] = {
                "error": type(exc).__name__
            }

    elapsed = time.perf_counter() - started

    report = {
        "status": (
            "successful" if successful else "partial_failure"
        ),
        "duration_seconds": round(elapsed, 3),
        "results": results
    }

    print("\n" + "=" * 60)
    print(json.dumps(report, indent=4))
    print("=" * 60)

    return successful


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--watch",
        action="store_true"
    )

    parser.add_argument(
        "--interval",
        type=int,
        default=60
    )

    args = parser.parse_args()

    if args.interval < 5:
        parser.error("Interval must be at least 5 seconds")

    if not args.watch:
        raise SystemExit(0 if run_sync() else 1)

    print(
        f"Automatic synchronization enabled: "
        f"{args.interval} seconds"
    )

    try:
        while True:
            run_sync()

            print(
                f"\nNext synchronization in "
                f"{args.interval} seconds"
            )

            time.sleep(args.interval)

    except KeyboardInterrupt:
        print("\nSynchronization worker stopped")


if __name__ == "__main__":
    main()
