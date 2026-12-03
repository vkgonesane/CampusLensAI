import json

from app.evidence_sync import sync_evidence


def main():
    print("Starting CampusLens evidence synchronization")
    print("-" * 50)

    summary = sync_evidence()

    print("-" * 50)
    print(json.dumps(summary, indent=4))

    successful = (
        summary["recorded"]
        + summary["already_verified"]
    )

    if successful != summary["total"]:
        raise SystemExit(1)

    print("EVIDENCE SYNCHRONIZATION SUCCESSFUL")


if __name__ == "__main__":
    main()
