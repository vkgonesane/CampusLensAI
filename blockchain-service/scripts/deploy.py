import json
from pathlib import Path
from web3 import Web3

BASE_DIR = Path(__file__).resolve().parents[1]

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    raise RuntimeError("Blockchain is not connected")

if w3.eth.chain_id != 31337:
    raise RuntimeError("Unexpected blockchain network")

artifact_path = (
    BASE_DIR
    / "artifacts"
    / "contracts"
    / "CampusLensAudit.sol"
    / "CampusLensAudit.json"
)

artifact = json.loads(artifact_path.read_text(encoding="utf-8"))

account = w3.eth.accounts[0]

contract = w3.eth.contract(
    abi=artifact["abi"],
    bytecode=artifact["bytecode"]
)

print("Deploying CampusLensAudit...")

tx_hash = contract.constructor().transact({
    "from": account
})

receipt = w3.eth.wait_for_transaction_receipt(
    tx_hash,
    timeout=60
)

if receipt.status != 1:
    raise RuntimeError("Deployment failed")

deployment = {
    "contract_address": receipt.contractAddress,
    "deployer": account,
    "chain_id": w3.eth.chain_id,
    "transaction_hash": Web3.to_hex(tx_hash),
    "block_number": receipt.blockNumber,
    "gas_used": receipt.gasUsed,
    "abi": artifact["abi"]
}

output_path = BASE_DIR / "deployment.json"

output_path.write_text(
    json.dumps(deployment, indent=2),
    encoding="utf-8"
)

print("Deployment successful")
print("Contract address:", receipt.contractAddress)
print("Transaction hash:", Web3.to_hex(tx_hash))
print("Block number:", receipt.blockNumber)
print("Gas used:", receipt.gasUsed)
print("Deployment saved to:", output_path)
