import json
import hashlib
from pathlib import Path
from uuid import uuid4
from web3 import Web3
from web3.exceptions import ContractLogicError

BASE_DIR = Path(__file__).resolve().parents[1]

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

deployment = json.loads(
    (BASE_DIR / "deployment.json").read_text(encoding="utf-8")
)

contract = w3.eth.contract(
    address=deployment["contract_address"],
    abi=deployment["abi"]
)

owner = w3.eth.accounts[0]
unauthorized = w3.eth.accounts[1]

record_id = hashlib.sha256(uuid4().bytes).digest()
data_hash = hashlib.sha256(b"CampusLens security test").digest()
modified_hash = hashlib.sha256(b"Modified record").digest()


def expect_revert(function, sender, reason):
    try:
        function.call({"from": sender})
    except ContractLogicError as exc:
        assert reason in str(exc), str(exc)
        return
    raise AssertionError("Expected contract rejection")


# Test 1: Unauthorized writer
expect_revert(
    contract.functions.recordAudit(record_id, data_hash),
    unauthorized,
    "Unauthorized writer"
)
print("PASS: Unauthorized writer rejected")

# Test 2: Authorized writer
tx = contract.functions.recordAudit(
    record_id, data_hash
).transact({"from": owner})

receipt = w3.eth.wait_for_transaction_receipt(tx, timeout=60)
assert receipt.status == 1

print("PASS: Authorized writer accepted")

# Test 3: Duplicate record prevention
expect_revert(
    contract.functions.recordAudit(record_id, modified_hash),
    owner,
    "Record already exists"
)
print("PASS: Duplicate record rejected")

# Test 4: Original record remains intact
assert contract.functions.verifyRecord(
    record_id, data_hash
).call() is True

print("PASS: Original record preserved")

# Test 5: Nonexistent record
unknown_id = hashlib.sha256(uuid4().bytes).digest()

assert contract.functions.recordExists(unknown_id).call() is False

assert contract.functions.verifyRecord(
    unknown_id, data_hash
).call() is False

print("PASS: Nonexistent record rejected")

print("ALL 5 SECURITY CHECKS PASSED")
