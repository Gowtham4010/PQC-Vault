
from flask import Flask, jsonify, request, send_from_directory
from blockchain.etherscan_client import get_wallet_data

app = Flask(__name__, static_folder="static")


@app.route("/")
def home():
    return send_from_directory("static", "index.html")


@app.route("/api/health")
def health_check():
    return jsonify({
        "status": "success",
        "message": "PQC-Vault backend is running!",
        "project": "PQC-Vault"
    })


@app.route("/api/wallet/analyze", methods=["POST"])
def analyze_wallet():
    data = request.get_json(silent=True) or {}
    address = data.get("address", "")

    try:
        wallet_data = get_wallet_data(address)
        return jsonify({
            "status": "success",
            "wallet": wallet_data
        })

    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except RuntimeError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 502


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5001)
