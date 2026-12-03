from contextlib import contextmanager
from pathlib import Path

import psycopg
from psycopg.rows import dict_row
from dotenv import dotenv_values


BACKEND_ROOT = Path(r"C:\Project\CampusLensAI\backend")

SOURCE_ENV = BACKEND_ROOT / ".env"


def get_source_database_url():
    if not SOURCE_ENV.is_file():
        raise FileNotFoundError("Backend configuration not found")

    config = dotenv_values(SOURCE_ENV)

    url = config.get("DATABASE_URL")

    if not url:
        raise RuntimeError("Source DATABASE_URL is missing")

    scheme, separator, remainder = url.partition("://")

    if not separator or scheme.split("+")[0] not in (
        "postgresql", "postgres"
    ):
        raise RuntimeError("PostgreSQL database required")

    return "postgresql://" + remainder


@contextmanager
def get_source_db():
    connection = psycopg.connect(
        get_source_database_url(),
        row_factory=dict_row,
        connect_timeout=5,
        options="-c default_transaction_read_only=on"
    )

    try:
        connection.read_only = True

        with connection.cursor() as cursor:
            cursor.execute("SHOW transaction_read_only")

            if cursor.fetchone()["transaction_read_only"] != "on":
                raise RuntimeError("Read-only transaction required")

        yield connection

    finally:
        connection.rollback()
        connection.close()


def get_source_summary():
    tables = (
        "campus_signals",
        "signal_activities",
        "signal_attachments"
    )

    summary = {}

    with get_source_db() as connection:
        with connection.cursor() as cursor:
            for table in tables:
                cursor.execute(
                    f"SELECT COUNT(*) AS total FROM {table}"
                )

                summary[table] = cursor.fetchone()["total"]

    return summary
