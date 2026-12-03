import json
import sqlite3
from threading import RLock

from app.audit_service import record_audit, verify_audit
from app.audit_repository import (
    create_pending_record,
    confirm_record,
    get_local_record,
    get_pending_records,
    get_signal_history
)
from app.blockchain_client import get_blockchain
from app.hashing import hash_data, hash_record_id

write_lock = RLock()


def reconcile_record(record_id: str):
    with write_lock:
        local = get_local_record(record_id)

        if local is None:
            raise LookupError("Local audit record not found")

        data = json.loads(local["payload"])
        expected_hash = "0x" + hash_data(data).hex()

        if expected_hash != local["data_hash"]:
            raise RuntimeError("Local payload integrity mismatch")

        w3, contract, account = get_blockchain()
        record_key = hash_record_id(record_id)

        exists = contract.functions.recordExists(
            record_key
        ).call()

        if exists:
            verified = contract.functions.verifyRecord(
                record_key,
                hash_data(data)
            ).call()

            if not verified:
                raise RuntimeError("Blockchain integrity mismatch")

            if local["status"] == "confirmed":
                return local

            logs = contract.events.AuditRecorded().get_logs(
                from_block=0,
                to_block="latest",
                argument_filters={"recordId": record_key}
            )

            if len(logs) != 1:
                raise RuntimeError("Audit transaction not found")

            receipt = w3.eth.get_transaction_receipt(
                logs[0]["transactionHash"]
            )

            result = {
                "record_id": record_id,
                "data_hash": expected_hash,
                "transaction_hash": w3.to_hex(
                    receipt.transactionHash
                ),
                "block_number": receipt.blockNumber,
                "gas_used": receipt.gasUsed,
                "status": "confirmed"
            }

        else:
            if local["status"] == "confirmed":
                raise RuntimeError(
                    "Previously confirmed blockchain record is missing"
                )

            result = record_audit(record_id, data)

        confirm_record(record_id, result)

        return get_local_record(record_id)


def create_persistent_audit(record_id: str, data: dict):
    with write_lock:
        try:
            create_pending_record(record_id, data)
        except sqlite3.IntegrityError as exc:
            raise ValueError(
                "Audit record already exists"
            ) from exc

        return reconcile_record(record_id)


def recover_pending_audits():
    results = []

    with write_lock:
        for record in get_pending_records():
            record_id = record["record_id"]

            try:
                reconcile_record(record_id)

                results.append({
                    "record_id": record_id,
                    "status": "confirmed"
                })

            except Exception as exc:
                results.append({
                    "record_id": record_id,
                    "status": "pending",
                    "error": type(exc).__name__
                })

    return {
        "processed": len(results),
        "confirmed": sum(
            r["status"] == "confirmed" for r in results
        ),
        "pending": sum(
            r["status"] == "pending" for r in results
        ),
        "results": results
    }


def verify_persistent_audit(record_id: str):
    local = get_local_record(record_id)

    if local is None:
        raise LookupError("Local audit record not found")

    data = json.loads(local["payload"])

    result = verify_audit(record_id, data)

    result["local_status"] = local["status"]
    result["local_hash_matches"] = (
        result["computed_hash"] == local["data_hash"]
    )

    return result


def retrieve_signal_history(signal_id: int):
    return {
        "signal_id": signal_id,
        "records": get_signal_history(signal_id)
    }
