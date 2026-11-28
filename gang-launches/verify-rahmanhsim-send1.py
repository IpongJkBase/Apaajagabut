import json, time
from web3 import Web3
from web3.middleware import ExtraDataToPOAMiddleware

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.bnbchain.org"))
w3.middleware_onion.inject(ExtraDataToPOAMiddleware, layer=0)
tx_hash = "0x1f7afa10c0103c7bbe6832169a65a491bc51701d06f19e93ef0be697047b9bf6"

rcpt = None
for _ in range(40):
    try:
        rcpt = w3.eth.get_transaction_receipt(tx_hash)
        if rcpt is not None:
            break
    except Exception:
        pass
    time.sleep(2)
print("receipt:", rcpt is not None, "status:", rcpt.status if rcpt else None, "block:", rcpt.blockNumber if rcpt else None, "gas:", rcpt.gasUsed if rcpt else None)
tx = w3.eth.get_transaction(tx_hash)
print("gasPrice_gwei:", tx.gasPrice / 1e9)
print("from:", tx["from"])
print("to:", tx["to"])
print("value_wei:", tx["value"])
print("value_bnb:", tx["value"] / 1e18)
bal_from = w3.eth.get_balance("0xDF96987BbfAF8DD4551dF1CE4C04eAea28bD326C")
print("sender_bnb_wei:", bal_from)
bal_to = w3.eth.get_balance("0x0c10510FA72719d959deBD10e660013914adf0F9")
print("recipient_bnb_wei:", bal_to)

with open("rahmanhsim-send1-verified.json","w") as f:
    json.dump({"tx": tx_hash, "block": rcpt.blockNumber, "gasUsed": rcpt.gasUsed, "gasPriceWei": tx.gasPrice,
               "valueWei": tx["value"], "senderBnbWei": bal_from, "recipientBnbWei": bal_to}, f, indent=2)
