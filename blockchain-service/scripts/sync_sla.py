import json

from app.sla_sync import sync_sla


def main():
    print("Starting CampusLens SLA synchronization")
    print("-" * 50)

    summary = sync_sla()

    print("-" * 50)
    print(json.dumps(summary, indent=4))

    if summary["total"] == 0:
        print("No historical SLA outcomes available")
        return

    successful = (
        summary["recorded"]
        + summary["already_verified"]
    )

    if successful != summary["total"]:
        raise SystemExit(1)

    print("SLA SYNCHRONIZATION SUCCESSFUL")


if __name__ == "__main__":
    main()
