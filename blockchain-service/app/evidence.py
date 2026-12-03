import hashlib
from pathlib import Path


def calculate_evidence_hash(file_path):
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("Evidence file not found")

    digest = hashlib.sha256()
    size = 0

    with path.open("rb") as file:
        while chunk := file.read(65536):
            digest.update(chunk)
            size += len(chunk)

    return {
        "sha256": digest.hexdigest(),
        "file_size": size
    }


def build_evidence_event(
    signal_id,
    attachment_id,
    actor_id,
    file_path
):
    fingerprint = calculate_evidence_hash(file_path)

    return {
        "signal_id": signal_id,
        "event": "evidence_registered",
        "attachment_id": attachment_id,
        "actor_id": actor_id,
        **fingerprint
    }
