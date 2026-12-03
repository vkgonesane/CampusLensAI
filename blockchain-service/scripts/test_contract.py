import json
import hashlib
from pathlib import Path
from uuid import uuid4
from web3 import Web3

BASE_DIR = Path(__file__).resolve().parents[1]

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

deployment = json.loads(
    (BASE_DIR / "deployment.json").read_text(encoding="utf-8")
)

contract = w3.eth.contract(
    address=deployment["contract_address"],
    abi=deployment["abi"]
)

account = w3.eth.accounts[0]

record_id = hashlib.sha256(uuid4().bytes).digest()

original_data = b"Signal 42: Water leakage reported"
modified_data = b"Signal 42: Issue resolved"

original_hash = hashlib.sha256(original_data).digest()
modified_hash = hashlib.sha256(modified_data).digest()

print("Recording audit event...")

tx_hash = contract.functions.recordAudit(
    record_id,
    original_hash
).transact({"from": account})

receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

assert receipt.status == 1

print("Transaction:", Web3.to_hex(tx_hash))
print("Block:", receipt.blockNumber)
print("Gas used:", receipt.gasUsed)

original_valid = contract.functions.verifyRecord(
    record_id, original_hash
).call()

modified_valid = contract.functions.verifyRecord(
    record_id, modified_hash
).call()

assert original_valid is True
assert modified_valid is False

print("Original record verified:", original_valid)
print("Modified record verified:", modified_valid)
print("Tampering detected:", not modified_valid)
print("Total records:", contract.functions.totalRecords().call())

print("ALL BASIC CHECKS PASSED")
