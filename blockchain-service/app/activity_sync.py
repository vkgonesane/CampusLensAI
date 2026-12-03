from datetime import timezone

from app.source_database import get_source_db
from app.integration_client import submit_audit
from app.hashing import hash_data


def fetch_activities():
    with get_source_db() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    id,
                    signal_id,
                    actor_id,
                    action,
                    from_status,
                    to_status,
                    note,
                    metadata,
                    created_at
                FROM signal_activities
                ORDER BY id ASC
            """)

            return cursor.fetchall()


def build_activity_event(activity):
    timestamp = activity["created_at"]

    if timestamp.tzinfo is None:
        raise ValueError("Activity timestamp must be timezone-aware")

    return {
        "schema_version": 1,
        "source": "campuslens",
        "activity_id": activity["id"],
        "signal_id": activity["signal_id"],
        "actor_id": activity["actor_id"],
        "event": activity["action"],
        "from_status": activity["from_status"],
        "to_status": activity["to_status"],
        "note_hash": hash_data(activity["note"]).hex(),
        "metadata_hash": hash_data(activity["metadata"]).hex(),
        "created_at": timestamp.astimezone(
            timezone.utc
        ).isoformat()
    }


def sync_activities():
    activities = fetch_activities()

    summary = {
        "total": len(activities),
        "recorded": 0,
        "already_verified": 0,
        "integrity_mismatch": 0,
        "pending_or_missing": 0,
        "failed": 0
    }

    for activity in activities:
        record_id = f"campuslens-activity-{activity['id']}"

        try:
            event = build_activity_event(activity)

            result = submit_audit(record_id, event)

            status = result["status"]

            summary[status] += 1

            print(f"{record_id}: {status}")

        except Exception as exc:
            summary["failed"] += 1

            print(
                f"{record_id}: failed "
                f"({type(exc).__name__})"
            )

    return summary
