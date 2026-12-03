import json
from pathlib import Path
from web3 import Web3

BASE_DIR = Path(__file__).resolve().parents[1]

RPC_URL = "http://127.0.0.1:8545"


def get_blockchain():
    w3 = Web3(
        Web3.HTTPProvider(
            RPC_URL,
            request_kwargs={"timeout": 10}
        )
    )

    if not w3.is_connected():
        raise RuntimeError("Blockchain unavailable")

    deployment = json.loads(
        (BASE_DIR / "deployment.json").read_text(
            encoding="utf-8"
        )
    )

    if w3.eth.chain_id != deployment["chain_id"]:
        raise RuntimeError("Blockchain network mismatch")

    address = Web3.to_checksum_address(
        deployment["contract_address"]
    )

    if not w3.eth.get_code(address):
        raise RuntimeError("Smart contract not deployed")

    contract = w3.eth.contract(
        address=address,
        abi=deployment["abi"]
    )

    account = Web3.to_checksum_address(
        deployment["deployer"]
    )

    if contract.functions.owner().call() != account:
        raise RuntimeError("Contract owner mismatch")

    return w3, contract, account
