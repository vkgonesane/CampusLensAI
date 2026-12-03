import hashlib
import json


def hash_data(data: dict) -> bytes:
    serialized = json.dumps(
        data,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False
    )

    return hashlib.sha256(
        serialized.encode("utf-8")
    ).digest()


def hash_record_id(record_id: str) -> bytes:
    return hashlib.sha256(
        record_id.encode("utf-8")
    ).digest()
