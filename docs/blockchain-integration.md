# CampusLens AI - Blockchain Integration

## Repository

https://github.com/vkgonesane/CampusLensAI

Branch: blockchain-audit
Reference commit: 7199be7
Directory: blockchain-service/

## Architecture

The blockchain service operates independently of the core
CampusLens backend.

Core backend:
- FastAPI
- PostgreSQL
- Port 8000

Blockchain service:
- FastAPI
- Web3.py
- SQLite
- Port 8001

Blockchain network:
- Ethereum development network
- Hardhat
- Solidity smart contracts
- Port 8545

## Purpose

The blockchain layer provides cryptographic integrity
verification for campus accountability records.

It is not a cryptocurrency or payment system.

## Implemented Capabilities

- SHA-256 cryptographic commitments
- Blockchain transaction recording
- Read-only PostgreSQL polling integration
- Activity accountability records
- Evidence integrity verification
- SLA accountability records
- Tamper detection
- Verification APIs
- API key protection

## Integration Architecture

Frontend
    |
Authenticated CampusLens Backend
    |
Secure Blockchain Gateway (Pending)
    |
Blockchain Audit Service
    |
Ethereum Smart Contract

## Frontend Requirements

Students:
- Understandable verification indicators
- Verified resolution history
- Evidence verification where authorized

Department staff:
- Work activity verification
- Resolution evidence integrity

Supervisors:
- Resolution accountability
- Verified activity history
- Evidence integrity indicators

Administrators:
- Accountability dashboard
- Verification statistics
- Integrity mismatch monitoring
- SLA accountability
- Expandable transaction details

## Security Requirements

Never expose blockchain API keys in frontend source code.

Never place private credentials in EXPO_PUBLIC variables.

Never connect the frontend directly to Ethereum.

A secure authenticated backend gateway must be implemented
before live frontend integration.

The gateway must enforce role-based access and ownership
permissions.

## Verification States

Suggested frontend states:

- Verified
- Pending
- Integrity mismatch
- Unavailable

These are proposed UI states, not confirmed API enum values.

Map actual backend verification responses to these states.

Never display successful verification without a genuine
verification result.

## Previous Experimental Validation

Local prototype testing recorded:

- 94 blockchain commitments
- 54 out of 54 source verification checks passed
- 53 out of 53 tamper detection checks passed
- Zero pending commitments at the recorded checkpoint

These are historical local experimental results,
not production guarantees.

## Known Limitations

- Local Hardhat blockchain state may reset.
- Polling introduces synchronization delays.
- The secure backend gateway remains unfinished.
- Production blockchain infrastructure is not configured.
- Frontend integration has not been implemented.
- Production scalability and security remain unverified.

## Development Instructions

Ordinary frontend development does not require the
blockchain service to be running.

Prepare reusable verification components separately.

Use clearly identified mock data during UI development.

Coordinate live integration with the backend developer.

Do not merge blockchain-audit into frontend-core without
review and approval.
