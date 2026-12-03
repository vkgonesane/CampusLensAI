import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Depends

from app.schemas import AuditRequest
from app.auth import require_api_key
from app.database import initialize_database
from app.blockchain_client import get_blockchain
from app.audit_service import verify_audit, get_audit_record
from app.audit_repository import get_local_record, get_pending_records
from app.persistent_audit import (
    create_persistent_audit,
    verify_persistent_audit,
    retrieve_signal_history,
    recover_pending_audits
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="CampusLens Blockchain Service",
    description="Blockchain-backed audit and integrity verification",
    version="1.1.0",
    lifespan=lifespan
)

protected = [Depends(require_api_key)]


@app.get("/")
def root():
    return {
        "service": "CampusLens Blockchain Service",
        "version": "1.1.0"
    }


@app.get("/health")
def health():
    try:
        w3, contract, _ = get_blockchain()

        return {
            "status": "healthy",
            "blockchain_connected": True,
            "chain_id": w3.eth.chain_id,
            "contract_address": contract.address,
            "latest_block": w3.eth.block_number,
            "total_records": contract.functions.totalRecords().call(),
            "pending_records": len(get_pending_records())
        }

    except Exception:
        logger.exception("Health check failed")
        raise HTTPException(503, "Blockchain unavailable")


@app.post(
    "/audit/record",
    status_code=201,
    dependencies=protected
)
def create_record(request: AuditRequest):
    try:
        return create_persistent_audit(
            request.record_id,
            request.data
        )

    except ValueError as exc:
        raise HTTPException(409, str(exc))

    except Exception:
        logger.exception("Audit recording failed")
        raise HTTPException(
            503,
            "Audit recording failed; check pending records"
        )


@app.post("/audit/verify", dependencies=protected)
def verify_record(request: AuditRequest):
    try:
        return verify_audit(
            request.record_id,
            request.data
        )

    except Exception:
        logger.exception("Verification failed")
        raise HTTPException(503, "Verification failed")


@app.get("/audit/records/{record_id}", dependencies=protected)
def retrieve_record(record_id: str):
    try:
        return get_audit_record(record_id)

    except LookupError:
        raise HTTPException(404, "Audit record not found")

    except Exception:
        logger.exception("Retrieval failed")
        raise HTTPException(503, "Blockchain unavailable")


@app.get("/audit/local/{record_id}", dependencies=protected)
def retrieve_local_record(record_id: str):
    record = get_local_record(record_id)

    if record is None:
        raise HTTPException(404, "Local record not found")

    return record


@app.get("/audit/integrity/{record_id}", dependencies=protected)
def verify_stored_record(record_id: str):
    try:
        return verify_persistent_audit(record_id)

    except LookupError:
        raise HTTPException(404, "Local record not found")

    except Exception:
        logger.exception("Integrity verification failed")
        raise HTTPException(503, "Integrity verification failed")


@app.get("/audit/history/{signal_id}", dependencies=protected)
def signal_history(signal_id: int):
    return retrieve_signal_history(signal_id)


@app.get("/audit/pending", dependencies=protected)
def pending_records():
    return get_pending_records()


@app.post("/audit/recover", dependencies=protected)
def recover_records():
    return recover_pending_audits()
