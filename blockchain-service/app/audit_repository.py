import json

from app.database import get_db
from app.hashing import hash_data


def create_pending_record(record_id: str, data: dict):
    payload = json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False
    )

    data_hash = "0x" + hash_data(data).hex()

    with get_db() as db:
        db.execute("""
            INSERT INTO audit_events (
                record_id,
                signal_id,
                event_type,
                payload,
                data_hash,
                status
            )
            VALUES (?, ?, ?, ?, ?, 'pending')
        """, (
            record_id,
            data.get("signal_id"),
            data.get("event"),
            payload,
            data_hash
        ))


def confirm_record(record_id: str, result: dict):
    with get_db() as db:
        cursor = db.execute("""
            UPDATE audit_events
            SET transaction_hash = ?,
                block_number = ?,
                gas_used = ?,
                status = 'confirmed',
                confirmed_at = CURRENT_TIMESTAMP
            WHERE record_id = ?
              AND data_hash = ?
              AND status = 'pending'
        """, (
            result["transaction_hash"],
            result["block_number"],
            result["gas_used"],
            record_id,
            result["data_hash"]
        ))

        if cursor.rowcount != 1:
            raise RuntimeError("Audit confirmation mismatch")


def get_local_record(record_id: str):
    with get_db() as db:
        row = db.execute("""
            SELECT * FROM audit_events
            WHERE record_id = ?
        """, (record_id,)).fetchone()

        return dict(row) if row else None


def get_signal_history(signal_id: int):
    with get_db() as db:
        rows = db.execute("""
            SELECT * FROM audit_events
            WHERE signal_id = ?
            ORDER BY created_at ASC, rowid ASC
        """, (signal_id,)).fetchall()

        return [dict(row) for row in rows]


def get_pending_records():
    with get_db() as db:
        rows = db.execute("""
            SELECT * FROM audit_events
            WHERE status = 'pending'
            ORDER BY created_at ASC, rowid ASC
        """).fetchall()

        return [dict(row) for row in rows]
