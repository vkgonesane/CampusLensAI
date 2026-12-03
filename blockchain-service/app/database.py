import sqlite3
from pathlib import Path
from contextlib import contextmanager

BASE_DIR = Path(__file__).resolve().parents[1]
DATABASE_PATH = BASE_DIR / "audit.db"


@contextmanager
def get_db():
    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=30
    )
    connection.row_factory = sqlite3.Row

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def initialize_database():
    with get_db() as db:
        db.execute("PRAGMA journal_mode=WAL")

        db.execute("""
            CREATE TABLE IF NOT EXISTS audit_events (
                record_id TEXT PRIMARY KEY,
                signal_id INTEGER,
                event_type TEXT,
                payload TEXT NOT NULL,
                data_hash TEXT NOT NULL,
                transaction_hash TEXT,
                block_number INTEGER,
                gas_used INTEGER,
                status TEXT NOT NULL DEFAULT 'pending',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                confirmed_at TEXT
            )
        """)

        db.execute("""
            CREATE INDEX IF NOT EXISTS idx_audit_signal
            ON audit_events(signal_id)
        """)

        db.execute("""
            CREATE INDEX IF NOT EXISTS idx_audit_status
            ON audit_events(status)
        """)
