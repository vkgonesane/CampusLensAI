from datetime import datetime, timezone


def normalize_timestamp(value):
    timestamp = datetime.fromisoformat(
        value.replace("Z", "+00:00")
    )

    if timestamp.tzinfo is None:
        raise ValueError("Timezone-aware timestamp required")

    return timestamp.astimezone(timezone.utc)


def build_sla_event(
    signal_id,
    deadline,
    evaluated_at,
    resolved_at=None
):
    deadline_dt = normalize_timestamp(deadline)
    evaluated_dt = normalize_timestamp(evaluated_at)

    resolved_dt = (
        normalize_timestamp(resolved_at)
        if resolved_at is not None
        else None
    )

    if resolved_dt and resolved_dt > evaluated_dt:
        raise ValueError("Resolution cannot occur after evaluation")

    comparison_time = resolved_dt or evaluated_dt

    breached = comparison_time > deadline_dt

    overdue_seconds = max(
        0,
        (comparison_time - deadline_dt).total_seconds()
    )

    if resolved_dt is not None:
        status = "resolved_late" if breached else "resolved_on_time"
    else:
        status = "overdue" if breached else "within_sla"

    return {
        "signal_id": signal_id,
        "event": "sla_evaluated",
        "deadline": deadline_dt.isoformat(),
        "evaluated_at": evaluated_dt.isoformat(),
        "resolved_at": (
            resolved_dt.isoformat() if resolved_dt else None
        ),
        "sla_status": status,
        "sla_breached": breached,
        "overdue_seconds": overdue_seconds
    }
