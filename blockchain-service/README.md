# CampusLens Blockchain Audit Service

An independent blockchain-based audit and integrity verification
microservice for CampusLens AI.

## Overview

The service provides tamper-evident audit commitments for campus
incident activities, uploaded evidence and SLA accountability.

It integrates with the existing CampusLens PostgreSQL database
through read-only transactions without modifying the original
backend source code.

## Technology Stack

- Python 3.13.1
- FastAPI
- Solidity 0.8.28
- Hardhat 3.24.0
- Ethereum local development network
- Web3.py
- PostgreSQL
- SQLite
- SHA-256
- Psycopg
- HTTPX

## Architecture

CampusLens Backend
    -> PostgreSQL
    -> Read-only Synchronization Worker
    -> Blockchain Audit API
    -> SQLite Persistent Audit Storage
    -> Ethereum Smart Contract

## Features

- Owner-restricted smart contract writes
- Duplicate record prevention
- Deterministic SHA-256 commitments
- Blockchain integrity verification
- Campus activity audit history
- Evidence fingerprint verification
- SLA accountability
- API key authentication
- Persistent pending-record storage
- Interrupted confirmation recovery
- Automatic polling-based synchronization
- Performance benchmarking

## Installation

From the blockchain-service directory:

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    npm ci
    npx hardhat compile

Create a local API key:

    .\.venv\Scripts\python.exe -c "import secrets; open('.env','x').write('BLOCKCHAIN_API_KEY='+secrets.token_hex(32)+'\n')"

Do not share or commit the generated .env file.

## Running the Service

### Terminal 1 - Ethereum Network

    npx hardhat node --hostname 127.0.0.1 --port 8545

### Terminal 2 - Deployment and API

For a fresh deployment with no existing audit database:

    .\.venv\Scripts\python.exe scripts/deploy.py

Start the API:

    .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001

API documentation:

    http://127.0.0.1:8001/docs

Health endpoint:

    http://127.0.0.1:8001/health

### Terminal 3 - Synchronization

Single synchronization:

    .\.venv\Scripts\python.exe -m scripts.sync_campuslens

Automatic synchronization:

    .\.venv\Scripts\python.exe -m scripts.sync_campuslens --watch --interval 30

The original CampusLens PostgreSQL database must be accessible.

The current source backend path is configured in
app/source_database.py:

    C:\Project\CampusLensAI\backend

Adjust this path for other installations.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Blockchain health |
| POST | /audit/record | Record audit commitment |
| POST | /audit/verify | Verify data integrity |
| GET | /audit/records/{record_id} | Retrieve blockchain record |
| GET | /audit/local/{record_id} | Retrieve local audit record |
| GET | /audit/integrity/{record_id} | Verify stored audit integrity |
| GET | /audit/history/{signal_id} | Retrieve signal audit history |
| GET | /audit/pending | Retrieve pending records |
| POST | /audit/recover | Recover pending records |

Audit endpoints require the X-API-Key header.

## Experimental Results

Experiment date: December 3, 2026.

| Metric | Result |
|---|---|
| Total blockchain records | 94 |
| CampusLens source commitments | 54 |
| Campus activity commitments | 44 |
| Evidence commitments | 2 |
| SLA commitments | 8 |
| Synthetic test and benchmark records | 40 |
| Pending records | 0 |
| Benchmark samples | 30 |
| Mean recording latency | 83.803 ms |
| Mean verification latency | 40.181 ms |
| P95 recording latency | 122.776 ms |
| P95 verification latency | 57.630 ms |
| Mean recording gas | 97455 |
| Contract deployment gas | 650991 |
| Live integration | Passed |

Detailed experimental evidence:

- benchmark_results.json
- integration_results.json

## Validation

The prototype was evaluated using smart contract access-control
tests, duplicate prevention tests, tamper detection, persistent
audit recovery, authenticated API tests, evidence integrity
tests, SLA verification and live backend integration.

The live integration experiment successfully recorded a newly
submitted CampusLens signal activity and verified the same
commitment during a subsequent synchronization cycle.

## Security and Privacy

Raw evidence files are not stored on-chain. The smart contract
stores cryptographic commitments and recording metadata.

Source activity notes and metadata are represented using hashes.

The integration uses read-only PostgreSQL transactions.
A dedicated least-privilege database account is recommended
for production deployment.

## Limitations

- The blockchain runs on a local Hardhat development network.
- The network is resettable and does not establish independent
  decentralized trust.
- Benchmark results represent local automining performance.
- Synchronization uses periodic full scans rather than
  event-driven ingestion.
- Historical records are protected only after anchoring.
- Source record deletion detection is not implemented.
- Pending-record recovery requires manual invocation.
- Unsalted hashes may expose low-entropy information to guessing.
- SLA reconstruction depends on existing activity metadata.
- Production security and scalability have not been established.
- Hardhat dependency audit warnings remain unresolved.
- Frontend blockchain visualization is outside the current scope.

## Important Operational Warning

Do not restart the existing Hardhat node during a demonstration.

Restarting the local network can invalidate existing deployment
and audit database references.

Do not reuse an existing SQLite audit database with a freshly
reset blockchain without an explicit recovery or migration plan.

## Project Status

Functional blockchain research prototype with verified live
CampusLens backend integration.

Production deployment and independent security auditing remain
future work.

## Testing Note

scripts/test_api.py is retained as a historical test for the
original unauthenticated API (v1.0).

For the current authenticated API (v1.1), use:

    .\.venv\Scripts\python.exe -m scripts.test_authenticated_api

Some test scripts create additional blockchain records.
Running them will change the experimental record counts.
