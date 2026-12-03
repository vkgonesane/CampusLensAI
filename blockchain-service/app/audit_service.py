from app.blockchain_client import get_blockchain
from app.hashing import hash_data, hash_record_id


def record_audit(record_id: str, data: dict):
    w3, contract, account = get_blockchain()

    record_key = hash_record_id(record_id)
    data_hash = hash_data(data)

    if contract.functions.recordExists(record_key).call():
        raise ValueError("Audit record already exists")

    tx_hash = contract.functions.recordAudit(
        record_key,
        data_hash
    ).transact({"from": account})

    receipt = w3.eth.wait_for_transaction_receipt(
        tx_hash,
        timeout=60
    )

    if receipt.status != 1:
        raise RuntimeError("Blockchain transaction failed")

    return {
        "record_id": record_id,
        "data_hash": w3.to_hex(data_hash),
        "transaction_hash": w3.to_hex(tx_hash),
        "block_number": receipt.blockNumber,
        "gas_used": receipt.gasUsed,
        "status": "confirmed"
    }


def verify_audit(record_id: str, data: dict):
    w3, contract, _ = get_blockchain()

    record_key = hash_record_id(record_id)
    data_hash = hash_data(data)

    exists = contract.functions.recordExists(
        record_key
    ).call()

    verified = contract.functions.verifyRecord(
        record_key,
        data_hash
    ).call()

    return {
        "record_id": record_id,
        "exists": exists,
        "verified": verified,
        "tampering_detected": exists and not verified,
        "computed_hash": w3.to_hex(data_hash)
    }


def get_audit_record(record_id: str):
    w3, contract, _ = get_blockchain()

    record_key = hash_record_id(record_id)

    if not contract.functions.recordExists(record_key).call():
        raise LookupError("Audit record not found")

    record = contract.functions.getRecord(
        record_key
    ).call()

    return {
        "record_id": record_id,
        "data_hash": w3.to_hex(record[0]),
        "timestamp": record[1],
        "recorded_by": record[2],
        "exists": record[3]
    }
