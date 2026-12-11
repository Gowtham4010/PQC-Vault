import os
import re
import requests
from decimal import Decimal
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.etherscan.io/v2/api"
API_KEY = os.getenv("ETHERSCAN_API_KEY")


def validate_address(address):
    return bool(
        isinstance(address, str)
        and re.fullmatch(r"0x[a-fA-F0-9]{40}", address)
    )


def etherscan_request(params):
    if not API_KEY or API_KEY == "YOUR_API_KEY_HERE":
        raise RuntimeError("Etherscan API key is not configured.")

    params["chainid"] = 1
    params["apikey"] = API_KEY

    try:
        response = requests.get(
            API_URL,
            params=params,
            timeout=20
        )
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as error:
        raise RuntimeError("Unable to connect to Etherscan.") from error
    except ValueError as error:
        raise RuntimeError("Invalid response from Etherscan.") from error

    if data.get("status") != "1":
        if data.get("result") == []:
            return []
        raise RuntimeError(str(data.get("result", "Etherscan request failed.")))

    return data.get("result")


def get_wallet_data(address):
    if not validate_address(address):
        raise ValueError("Please enter a valid Ethereum wallet address.")

    balance_result = etherscan_request({
        "module": "account",
        "action": "balance",
        "address": address,
        "tag": "latest"
    })

    transaction_result = etherscan_request({
        "module": "account",
        "action": "txlist",
        "address": address,
        "startblock": 0,
        "endblock": 99999999,
        "page": 1,
        "offset": 10,
        "sort": "desc"
    })

    balance_eth = Decimal(str(balance_result)) / Decimal("1000000000000000000")

    transactions = []

    for tx in transaction_result:
        value_eth = Decimal(tx["value"]) / Decimal("1000000000000000000")

        transactions.append({
            "hash": tx["hash"],
            "from": tx["from"],
            "to": tx["to"],
            "direction": (
                "Outgoing"
                if tx["from"].lower() == address.lower()
                else "Incoming"
            ),
            "amount_eth": float(value_eth),
            "timestamp": int(tx["timeStamp"]),
            "status": "Success" if tx.get("txreceipt_status") == "1" else "Failed"
        })

    return {
        "address": address,
        "balance_eth": float(balance_eth),
        "transaction_count": len(transactions),
        "transactions": transactions
    }
