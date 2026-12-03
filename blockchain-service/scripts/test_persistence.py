from uuid import uuid4

from app.persistent_audit import (
    create_persistent_audit,
    verify_persistent_audit,
    recover_pending_audits,
    retrieve_signal_history
)

from app.audit_repository import (
    create_pending_record,
    get_local_record
)

from app.audit_service import record_audit

record_id = f"persistent-test-{uuid4().hex}"

data = {
    "signal_id": 201,
    "event": "status_changed",
    "old_status": "assigned",
    "new_status": "in_progress"
}

result = create_persistent_audit(record_id, data)

assert result["status"] == "confirmed"
print("PASS: Persistent audit recorded")

assert get_local_record(record_id) is not None
print("PASS: SQLite record stored")

verification = verify_persistent_audit(record_id)

assert verification["verified"] is True
assert verification["local_hash_matches"] is True
print("PASS: Stored payload verified")

history = retrieve_signal_history(201)

assert any(
    r["record_id"] == record_id
    for r in history["records"]
)
print("PASS: Signal audit history")

pending_id = f"recovery-test-{uuid4().hex}"

create_pending_record(pending_id, data)

assert get_local_record(pending_id)["status"] == "pending"
print("PASS: Pending event persisted")

receipt_id = f"receipt-recovery-{uuid4().hex}"

create_pending_record(receipt_id, data)
record_audit(receipt_id, data)

assert get_local_record(receipt_id)["status"] == "pending"
print("PASS: Interrupted confirmation simulated")

recovery = recover_pending_audits()

assert get_local_record(pending_id)["status"] == "confirmed"
print("PASS: Pending transaction recovered")

assert get_local_record(receipt_id)["status"] == "confirmed"
print("PASS: Existing blockchain transaction reconciled")

print("Recovery result:", recovery)
print("ALL 8 PERSISTENCE AND RECOVERY CHECKS PASSED")
