from app.activity_sync import fetch_activities
from app.integration_client import submit_audit
from app.sla import build_sla_event


def sync_sla():
    activities = fetch_activities()

    deadlines = {}

    summary = {
        "total": 0,
        "recorded": 0,
        "already_verified": 0,
        "integrity_mismatch": 0,
        "pending_or_missing": 0,
        "skipped": 0,
        "failed": 0
    }

    for activity in activities:
        signal_id = activity["signal_id"]
        action = activity["action"]
        metadata = activity["metadata"] or {}

        if action in ("signal_created", "reopened"):
            deadlines[signal_id] = metadata.get("sla_due_at")
            continue

        if (
            action != "sla_breached"
            and activity["to_status"] != "closed"
        ):
            continue

        summary["total"] += 1

        record_id = f"campuslens-sla-{activity['id']}"

        try:
            deadline = (
                metadata.get("sla_due_at")
                or deadlines.get(signal_id)
            )

            if not deadline:
                summary["skipped"] += 1
                print(f"{record_id}: deadline unavailable")
                continue

            timestamp = activity["created_at"].isoformat()

            if action == "sla_breached":
                evaluated_at = metadata.get(
                    "checked_at"
                ) or timestamp

                resolved_at = None
            else:
                evaluated_at = timestamp
                resolved_at = timestamp

            event = build_sla_event(
                signal_id=signal_id,
                deadline=deadline,
                evaluated_at=evaluated_at,
                resolved_at=resolved_at
            )

            event.update({
                "schema_version": 1,
                "source": "campuslens",
                "activity_id": activity["id"],
                "actor_id": activity["actor_id"],
                "source_action": action,
                "resolution_basis": (
                    "closure_activity_timestamp"
                    if resolved_at else None
                )
            })

            result = submit_audit(record_id, event)

            status = result["status"]

            summary[status] += 1

            print(
                f"{record_id}: {status} "
                f"({event['sla_status']})"
            )

        except Exception as exc:
            summary["failed"] += 1

            print(
                f"{record_id}: failed "
                f"({type(exc).__name__})"
            )

    return summary
