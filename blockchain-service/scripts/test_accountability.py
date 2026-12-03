from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from app.evidence import build_evidence_event
from app.sla import build_sla_event
from app.persistent_audit import create_persistent_audit
from app.audit_service import verify_audit


with TemporaryDirectory() as directory:
    evidence = Path(directory) / "evidence.txt"
    evidence.write_bytes(b"Original resolution evidence")

    record_id = f"evidence-test-{uuid4().hex}"

    original = build_evidence_event(
        401, 1, 12, evidence
    )

    result = create_persistent_audit(record_id, original)

    assert result["status"] == "confirmed"
    print("PASS: Evidence fingerprint recorded")

    assert verify_audit(record_id, original)["verified"]
    print("PASS: Original evidence verified")

    evidence.write_bytes(b"Modified resolution evidence")

    modified = build_evidence_event(
        401, 1, 12, evidence
    )

    assert verify_audit(
        record_id, modified
    )["tampering_detected"]

    print("PASS: Evidence modification detected")


deadline = "2026-12-03T10:00:00+00:00"
evaluated = "2026-12-03T12:00:00+00:00"

on_time = build_sla_event(
    402, deadline, evaluated,
    "2026-12-03T09:00:00+00:00"
)

assert on_time["sla_status"] == "resolved_on_time"
assert on_time["sla_breached"] is False
print("PASS: On-time resolution identified")

late = build_sla_event(
    402, deadline, evaluated,
    "2026-12-03T11:00:00+00:00"
)

assert late["sla_breached"] is True
assert late["overdue_seconds"] == 3600
print("PASS: Late resolution identified")

overdue = build_sla_event(
    403, deadline, evaluated
)

assert overdue["sla_status"] == "overdue"
assert overdue["overdue_seconds"] == 7200
print("PASS: Unresolved SLA breach identified")

record_id = f"sla-test-{uuid4().hex}"

result = create_persistent_audit(record_id, late)

assert result["status"] == "confirmed"
print("PASS: SLA accountability recorded on blockchain")

modified_sla = {
    **late,
    "sla_breached": False
}

assert verify_audit(
    record_id, modified_sla
)["tampering_detected"]

print("PASS: SLA manipulation detected")

print("ALL 8 EVIDENCE AND SLA CHECKS PASSED")
