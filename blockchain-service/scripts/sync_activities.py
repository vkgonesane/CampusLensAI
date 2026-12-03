import json

from app.activity_sync import sync_activities


def main():
    print("Starting CampusLens activity synchronization")
    print("-" * 50)

    summary = sync_activities()

    print("-" * 50)
    print(json.dumps(summary, indent=4))

    unsuccessful = (
        summary["failed"]
        + summary["integrity_mismatch"]
        + summary["pending_or_missing"]
    )

    if unsuccessful:
        raise SystemExit(1)

    print("ACTIVITY SYNCHRONIZATION SUCCESSFUL")


if __name__ == "__main__":
    main()
