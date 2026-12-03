from datetime import timezone

from app.source_database import (
    get_source_db,
    BACKEND_ROOT
)
from app.integration_client import submit_audit
from app.evidence import build_evidence_event


UPLOAD_ROOT = (
    BACKEND_ROOT / "uploads" / "signals"
).resolve()


def fetch_attachments():
    with get_source_db() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    id,
                    signal_id,
                    uploaded_by,
                    file_path,
                    content_type,
                    file_size_bytes,
                    created_at
                FROM signal_attachments
                ORDER BY id ASC
            """)

            return cursor.fetchall()


def resolve_evidence_path(file_path):
    path = (BACKEND_ROOT / file_path).resolve()

    if not path.is_relative_to(UPLOAD_ROOT):
        raise ValueError("Evidence path outside upload directory")

    if not path.is_file():
        raise FileNotFoundError("Evidence file missing")

    return path


def build_attachment_event(attachment):
    path = resolve_evidence_path(
        attachment["file_path"]
    )

    event = build_evidence_event(
        signal_id=attachment["signal_id"],
        attachment_id=attachment["id"],
        actor_id=attachment["uploaded_by"],
        file_path=path
    )

    timestamp = attachment["created_at"]

    if timestamp.tzinfo is None:
        raise ValueError("Timezone-aware timestamp required")

    event.update({
        "schema_version": 1,
        "source": "campuslens",
        "content_type": attachment["content_type"],
        "declared_file_size": attachment["file_size_bytes"],
        "created_at": timestamp.astimezone(
            timezone.utc
        ).isoformat()
    })

    return event


def sync_evidence():
    attachments = fetch_attachments()

    summary = {
        "total": len(attachments),
        "recorded": 0,
        "already_verified": 0,
        "integrity_mismatch": 0,
        "pending_or_missing": 0,
        "missing_files": 0,
        "size_mismatch": 0,
        "failed": 0
    }

    for attachment in attachments:
        record_id = (
            f"campuslens-evidence-{attachment['id']}"
        )

        try:
            event = build_attachment_event(attachment)

            if event["file_size"] != event["declared_file_size"]:
                summary["size_mismatch"] += 1
                print(f"{record_id}: file size mismatch")
                continue

            result = submit_audit(record_id, event)

            status = result["status"]

            summary[status] += 1

            print(f"{record_id}: {status}")

        except FileNotFoundError:
            summary["missing_files"] += 1

            print(f"{record_id}: evidence file missing")

        except Exception as exc:
            summary["failed"] += 1

            print(
                f"{record_id}: failed "
                f"({type(exc).__name__})"
            )

    return summary
